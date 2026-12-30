"""Unit checks and real Blender acceptance. Works from a source checkout."""
import contextlib
import io
import json
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from glb_to_blender.cli import fingerprint, main, preflight

EXAMPLE = Path(__file__).resolve().parent.parent / "examples" / "case.glb"


def block(doc):
    js = json.dumps(doc).encode()
    js += b" " * (-len(js) % 4)
    return struct.pack("<4sIII4s", b"glTF", 2, 28 + len(js) + 4, len(js), b"JSON") + js + struct.pack(
        "<I4sI", 4, b"BIN\0", 0
    )


class ImportTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(prefix="model run ")
        self.addCleanup(directory.cleanup)
        self.folder = Path(directory.name)
        self.out = self.folder / "成果 01"
        self.source = self.folder / "input.glb"
        self.doc = {
            "asset": {"version": "2.0"}, "accessors": [{"count": 3}],
            "buffers": [{"byteLength": 4}],
            "meshes": [{"primitives": [{"attributes": {"POSITION": 0}}]}],
        }
        self.source.write_bytes(block(self.doc))

    def check_bad(self, pattern):
        self.source.write_bytes(block(self.doc))
        with self.assertRaisesRegex(ValueError, pattern):
            preflight(self.source)

    def invoke(self, file, *args):
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            rc = main([str(file), "--out", str(self.out), "--width-m", "0.38", "--yaw-deg", "-90", *args])
        report = json.loads((stderr if rc else stdout).getvalue())
        self.assertEqual(report["ok"], rc == 0)
        return report

    def test_sample(self):
        self.assertEqual(preflight(EXAMPLE, True), {"source_images": 3, "source_triangles": 17694})

    def test_external_image(self):
        self.doc["images"] = [{"uri": "other.png"}]
        self.check_bad("URI")

    def test_external_buffer(self):
        self.doc["buffers"][0]["uri"] = "other.bin"
        self.check_bad("URI")

    def test_data_uri(self):
        self.doc["images"] = [{"uri": "data:image/png;base64,"}]
        self.check_bad("URI")

    def test_non_triangles(self):
        self.doc["meshes"][0]["primitives"][0]["mode"] = 1
        self.check_bad("triangles")

    def test_animated_model(self):
        self.doc["animations"] = [{"name": "walk"}]
        self.check_bad("static")

    def test_incomplete_triangle(self):
        self.doc["accessors"][0]["count"] = 4
        self.check_bad("triangle")

    def test_incomplete_file(self):
        self.source.write_bytes(self.source.read_bytes()[:-1])
        self.assertIn("length", self.invoke(self.source)["error"])

    def test_missing_pbr(self):
        self.assertIn("material", self.invoke(self.source, "--require-pbr")["error"])

    def test_missing_normal_map(self):
        self.doc["materials"] = [{"pbrMetallicRoughness":
                                  {"baseColorTexture": {"index": 0}, "metallicRoughnessTexture": {"index": 0}}}]
        self.doc["textures"] = [{"source": 0}]
        self.doc["images"] = [{"bufferView": 0}]
        prim = self.doc["meshes"][0]["primitives"][0]
        prim.update({"material": 0, "attributes": {"POSITION": 0, "TEXCOORD_0": 1}})
        self.source.write_bytes(block(self.doc))
        self.assertIn("normalTexture", self.invoke(self.source, "--require-pbr")["error"])

    def test_existing_output_survives(self):
        self.out.mkdir()
        old = self.out / "asset.blend"
        old.write_bytes(b"existing")
        self.assertIn("exists", self.invoke(self.source)["error"])
        self.assertEqual(old.read_bytes(), b"existing")

    def test_bad_size(self):
        for value in ("nan", "inf", "-1", "0", "300"):
            with self.subTest(value=value):
                self.assertIn("width", self.invoke(self.source, "--width-m", value)["error"])

    def test_bad_executable(self):
        self.assertIn("Blender", self.invoke(self.source, "--blender", str(self.folder / "missing"))["error"])

    @patch("glb_to_blender.cli.shutil.which", return_value="blender")
    @patch("glb_to_blender.cli.subprocess.run", side_effect=subprocess.TimeoutExpired("blender", 1))
    def test_timeout(self, run, which):
        self.assertIn("timed out", self.invoke(self.source)["error"])
        self.assertFalse(self.out.exists())
        self.assertFalse(list(self.folder.glob(".glb-stage-*")))

    @patch("glb_to_blender.cli.shutil.which", return_value="blender")
    @patch("glb_to_blender.cli.subprocess.run",
           side_effect=[subprocess.CompletedProcess([], 0, "", ""), subprocess.CompletedProcess([], 7, "", "broken")])
    def test_second_pass_failure(self, run, which):
        self.assertIn("reopen failed", self.invoke(self.source)["error"])
        self.assertEqual(run.call_count, 2)
        for args, opts in run.call_args_list:
            self.assertIn("--disable-autoexec", args[0])
            self.assertNotIn("--python-expr", args[0])
            self.assertFalse(opts.get("shell"))
        self.assertFalse(self.out.exists())

    @unittest.skipUnless(shutil.which("blender"), "Blender executable required")
    def test_import_reopen(self):
        before = fingerprint(EXAMPLE)
        inputs = self.folder / "模型 01.glb"
        shutil.copyfile(EXAMPLE, inputs)
        result = self.invoke(inputs, "--require-pbr", "--level-base", "--require-support")
        self.assertTrue(result["ok"], result)
        self.assertTrue(result["verified_in_fresh_process"])
        self.assertEqual(before, fingerprint(inputs))
        self.assertTrue((self.out / "asset.blend").is_file())
        self.assertFalse((self.out / "preview.png").exists())
        self.assertEqual(result["triangles"], 17694)
        self.assertEqual(len(result["packed_images"]), 3)
        self.assertEqual(len(result["image_bindings"]), 4)
        self.assertAlmostEqual(result["floor_z_m"], 0.0, places=5)
        self.assertAlmostEqual(result["xyz_m"][0], 0.38, places=5)
        self.assertTrue(result["contact"]["centre_inside"])
        self.assertAlmostEqual(result["tilt_deg"], 11.98, delta=0.1)
        self.assertEqual(result, json.loads((self.out / "report.json").read_text(encoding="utf-8")))

    @unittest.skipUnless(shutil.which("blender"), "Blender executable required")
    def test_contact_control(self):
        error = self.invoke(EXAMPLE, "--require-support")
        self.assertIn("Contact patch", error["error"])
        self.assertFalse(self.out.exists())


if __name__ == "__main__":
    unittest.main()
