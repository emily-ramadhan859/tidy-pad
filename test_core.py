import tempfile
import unittest
from pathlib import Path

from tidy_pad import tidy_file, tidy_text


class TidyPadTests(unittest.TestCase):
    def test_trims_edges_and_collapses_blank_lines(self):
        source = "\n \t\nShopping  \n\n\t\nBread\t\n\n"
        self.assertEqual(tidy_text(source), "Shopping\n\nBread\n")

    def test_preserves_indentation_and_unicode(self):
        source = "  café  \n\tcatatan\t\n"
        self.assertEqual(tidy_text(source), "  café\n\tcatatan\n")

    def test_normalizes_mixed_newlines(self):
        self.assertEqual(tidy_text("one\r\ntwo\rthree"), "one\ntwo\nthree\n")

    def test_empty_and_whitespace_only_notes(self):
        for source in ("", " \t", "\r\n\t\n"):
            with self.subTest(source=source):
                self.assertEqual(tidy_text(source), "")

    def test_cleanup_is_idempotent(self):
        once = tidy_text("\nIdeas \r\n\r\n\r\n  next\t")
        self.assertEqual(tidy_text(once), once)

    def test_file_cleanup_and_unchanged_result(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "notes.txt"
            path.write_bytes("café  \r\n\r\n".encode("utf-8"))
            self.assertTrue(tidy_file(path))
            self.assertEqual(path.read_bytes(), "café\n".encode("utf-8"))
            self.assertFalse(tidy_file(path))

    def test_file_preserves_bom_and_trims_leading_blank_lines(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "notes.txt"
            path.write_bytes("\ufeff \t\r\n\r\n  café  \r\n\r\n".encode("utf-8"))
            self.assertTrue(tidy_file(path))
            expected = "\ufeff  café\n".encode("utf-8")
            self.assertEqual(path.read_bytes(), expected)
            self.assertFalse(tidy_file(path))
            self.assertEqual(path.read_bytes(), expected)

    def test_empty_bom_file_keeps_only_bom(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "notes.txt"
            path.write_bytes("\ufeff \t\r\n\t\n".encode("utf-8"))
            self.assertTrue(tidy_file(path))
            expected = "\ufeff".encode("utf-8")
            self.assertEqual(path.read_bytes(), expected)
            self.assertFalse(tidy_file(path))
            self.assertEqual(path.read_bytes(), expected)

    def test_missing_file_is_not_created(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing.txt"
            with self.assertRaises(FileNotFoundError):
                tidy_file(path)
            self.assertFalse(path.exists())


if __name__ == "__main__":
    unittest.main()
