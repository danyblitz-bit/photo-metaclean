import runpy
import tempfile
import unittest
from pathlib import Path

app = runpy.run_path(str(Path(__file__).with_name("__main__.py")))

class ImageTests(unittest.TestCase):
    def test_real_scan_boundary_and_orientation_are_preserved(self):
        app1 = app["jpeg_seg"](0xe1, app["minimal_exif_app1"](6))
        scan = b"\xff\xda\x00\x08\x01\x01\x00\x00\x3f\x00abc\xff\x00\xff\xd0\xff\xd9"
        jpeg = b"\xff\xd8" + app1 + app["jpeg_seg"](0xfe, b"private") + scan
        cleaned, _ = app["parse_jpeg"](jpeg)
        self.assertEqual(cleaned, b"\xff\xd8" + app1 + scan)
        self.assertEqual(app["parse_jpeg"](cleaned), (cleaned, []))

    def test_in_place_failure_retains_the_original(self):
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "photo.jpg"
            jpeg = b"\xff\xd8" + app["jpeg_seg"](0xfe, b"test") + b"\xff\xd9"
            p.write_bytes(jpeg)
            with patch.object(Path, "replace", side_effect=PermissionError), self.assertRaises(PermissionError):
                app["clean"](p, p)
            self.assertEqual(p.read_bytes(), jpeg)
            self.assertEqual(list(Path(d).iterdir()), [p])

    def test_unlisted_exif_fields_and_extended_xmp(self):
        # Replace the Orientation tag with an unknown private tag.
        segment = app["minimal_exif_app1"](6).replace(b"\x12\x01", b"\x99\x99")
        jpeg = (b"\xff\xd8" + app["jpeg_seg"](0xe1, segment)
                + app["jpeg_seg"](0xe1, b"http://ns.adobe.com/xmp/extension/\0hidden")
                + b"\xff\xd9")
        clean, meta = app["parse_jpeg"](jpeg)
        self.assertEqual(clean, b"\xff\xd8\xff\xd9")
        self.assertEqual(len(meta), 2)

    def test_comments_between_progressive_scans(self):
        scan = b"\xff\xda\x00\x08\x01\x01\x00\x00\x3f\x00abc\xff\x00\xff\xd0"
        jpeg = b"\xff\xd8" + scan + app["jpeg_seg"](0xfe, b"private") + scan + b"\xff\xd9"
        self.assertEqual(app["parse_jpeg"](jpeg)[0], b"\xff\xd8" + scan * 2 + b"\xff\xd9")

    def test_incomplete_files_fail_without_replacing_input(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / "image"
            for data in (b"\xff\xd8\xff\xe1\x00\x10short", app["PNG_SIG"] + b"\x00\x00\x00\x20tEXt"):
                with self.subTest(data=data):
                    p.write_bytes(data)
                    with self.assertRaises(ValueError):
                        app["clean"](p, p)
                    self.assertEqual(p.read_bytes(), data)

    def test_protect_existing_copy(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / "image"
            dest = Path(folder) / "copy"
            p.write_bytes(b"\xff\xd8\xff\xd9")
            dest.write_bytes(b"keep")
            with self.assertRaises(FileExistsError):
                app["clean"](p, dest)
            self.assertEqual(dest.read_bytes(), b"keep")
