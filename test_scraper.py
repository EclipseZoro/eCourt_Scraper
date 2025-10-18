import unittest
from datetime import datetime, timedelta
from ecourts_scraper import ECourtsScraper, ECourtsCLI
import os
import json


class TestECourtsScraper(unittest.TestCase):
    
    def setUp(self):
        self.scraper = ECourtsScraper()
        self.cli = ECourtsCLI()
        
    def test_session_initialization(self):
        self.assertIsNotNone(self.scraper.session)
        self.assertIn('User-Agent', self.scraper.session.headers)
        
    def test_date_formatting(self):
        test_date = datetime(2023, 10, 18)
        formatted = self.cli.format_date(test_date)
        self.assertEqual(formatted, "18-10-2023")
        
    def test_output_directory_creation(self):
        test_dir = "test_output"
        self.cli.output_dir = test_dir
        os.makedirs(self.cli.output_dir, exist_ok=True)
        self.assertTrue(os.path.exists(test_dir))
        os.rmdir(test_dir)
        
    def test_json_save_functionality(self):
        test_data = {"test": "data", "number": 123}
        filename = "test_file.json"
        self.cli.save_json(test_data, filename)
        
        filepath = os.path.join(self.cli.output_dir, filename)
        self.assertTrue(os.path.exists(filepath))
        
        with open(filepath, 'r') as f:
            loaded_data = json.load(f)
        self.assertEqual(loaded_data, test_data)
        
        os.remove(filepath)
        
    def test_parse_case_details_empty(self):
        result = self.scraper._parse_case_details("")
        self.assertIsInstance(result, dict)
        
    def test_parse_cause_list_empty(self):
        result = self.scraper._parse_cause_list("")
        self.assertIsInstance(result, list)
        
    def test_check_listing_no_listings(self):
        case_data = {"case_number": "123"}
        result = self.scraper.check_listing_for_dates(case_data, ["18-10-2023"])
        self.assertIsNone(result)
        
    def test_check_listing_with_match(self):
        case_data = {
            "listings": [
                {"date": "18-10-2023", "serial_number": "1", "court_name": "Court 1"}
            ]
        }
        result = self.scraper.check_listing_for_dates(case_data, ["18-10-2023"])
        self.assertIsNotNone(result)
        self.assertEqual(result["serial_number"], "1")


class TestURLConstruction(unittest.TestCase):
    
    def test_base_url(self):
        scraper = ECourtsScraper()
        self.assertTrue(scraper.BASE_URL.startswith("https://"))
        self.assertIn("ecourts", scraper.BASE_URL)


if __name__ == '__main__':
    unittest.main()
