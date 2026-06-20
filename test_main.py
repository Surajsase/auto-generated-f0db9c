import unittest
from unittest.mock import patch
from main import html_template, render_html

class TestNewsletterGenerator(unittest.TestCase):
    @patch('main.upstream_data')
    def test_render_html(self, mock_upstream_data):
        mock_upstream_data.get.return_value = 'Test newsletter'
        rendered_html = render_html(mock_upstream_data)
        self.assertIn('Test newsletter', rendered_html)

    def test_html_template(self):
        self.assertIn('<h1>Newsletter</h1>', html_template)

if __name__ == "__main__":
    unittest.main()