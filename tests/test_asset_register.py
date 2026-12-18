import unittest
import tempfile
import os
from models import Asset
from helpers import validate_asset,duplicate,load_assets

class TestAssetRegister(unittest.TestCase):
    def test_valid_asset(self):
        asset_id="A001"
        asset_name="Laptop"
        category="Electronics"
        status="Available"

        result=validate_asset(asset_id,asset_name,category,status)
        self.assertTrue(result)

    def test_invalid_asset(self):
        asset_id = "A002"
        asset_name = ""
        category = "Electronics"
        status = "Available"

        result = validate_asset(asset_id,asset_name,category,status)
        self.assertFalse(result)

    def test_duplicate_asset(self):
        asset = Asset("A001", "Laptop", "Electronics", "Available")
        assets = [asset]

        result = duplicate("A001", assets)
        self.assertTrue(result)

    
    def test_missing_data_file(self):    
        with self.assertRaises(FileNotFoundError): 
            load_assets("stu.txt")

    def test_load_existing_assets(self):
     with tempfile.TemporaryDirectory() as temp_dir:

        file_path = os.path.join(temp_dir, "assets.txt")

        with open(file_path, "w", encoding="utf-8") as file:
            file.write("A001, Laptop, Electronics, Available\n")
            file.write("A002, Desktop, Electronics, In Use\n")

        result = load_assets(file_path)

        self.assertEqual(result, ["A001", "A002"])

if __name__ == "__main__":
    unittest.main()
