import unittest
from unittest.mock import patch, MagicMock
from pathlib import Path
import os
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from pagestack.main import build_epub, convert_to_mobi

class TestMobiSupport(unittest.TestCase):

    @patch("pagestack.main.fetch_binary")
    @patch("pagestack.main.fetch_page")
    @patch("pagestack.main.extract_article")
    @patch("pagestack.main.clean_html")
    @patch("pagestack.main.epub.write_epub")
    @patch("builtins.open", new_callable=MagicMock)
    def test_direct_mobi_download(self, mock_open, mock_write_epub, mock_clean, mock_extract, mock_fetch_page, mock_fetch_binary):
        # Setup mocks
        mock_fetch_binary.return_value = (b"mobi_content", "application/x-mobipocket-ebook")
        
        urls = ["https://example.com/book.mobi"]
        output_path = "test.epub"
        
        # Call build_epub
        n = build_epub(urls, output_path, "Title", "Author", 30)
        
        # Verify fetch_binary was called for the mobi link
        mock_fetch_binary.assert_called_once()
        # Verify it opened a file to save the mobi
        mock_open.assert_called()
        # No chapters should be created for direct mobi
        self.assertEqual(n, 0)

    @patch("shutil.which")
    @patch("subprocess.run")
    def test_convert_to_mobi_calibre(self, mock_run, mock_which):
        # Setup mocks for Calibre
        mock_which.side_effect = lambda x: "/usr/bin/ebook-convert" if x == "ebook-convert" else None
        
        # Call convert_to_mobi
        success = convert_to_mobi("test.epub", "test.mobi")
        
        # Verify subprocess.run was called with ebook-convert
        self.assertTrue(success)
        mock_run.assert_called_once()
        args, _ = mock_run.call_args
        self.assertEqual(args[0], ["ebook-convert", "test.epub", "test.mobi"])

    @patch("shutil.which")
    @patch("subprocess.run")
    @patch("os.path.exists")
    @patch("shutil.move")
    def test_convert_to_mobi_kindlegen(self, mock_move, mock_exists, mock_run, mock_which):
        # Setup mocks for KindleGen
        mock_which.side_effect = lambda x: "/usr/bin/kindlegen" if x == "kindlegen" else None
        mock_exists.return_value = True
        
        # Call convert_to_mobi
        success = convert_to_mobi("test.epub", "test.mobi")
        
        # Verify subprocess.run was called with kindlegen
        self.assertTrue(success)
        mock_run.assert_called_once()
        args, _ = mock_run.call_args
        self.assertIn("kindlegen", args[0])

if __name__ == "__main__":
    unittest.main()
