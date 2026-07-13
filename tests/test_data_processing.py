"""
Birhan Energies - Unit Testing Suite
Validates modular architecture, calculation integrity, and error handling mechanics.
"""

import unittest
import os
import pandas as pd
import numpy as np
from src.data_processing import TimeSeriesPipeline

class TestTimeSeriesPipeline(unittest.TestCase):

    def setUp(self):
        """Set up an in-memory sample dataset simulating raw Brent prices."""
        self.test_csv_path = "tests/test_mock_prices.csv"
        self.mock_data = pd.DataFrame({
            "Date": ["20-May-87", "21-May-87", "22-May-87", "25-May-87", "26-May-87"],
            "Price": [18.50, 18.45, 18.55, 18.60, 18.20]
        })
        self.mock_data.to_csv(self.test_csv_path, index=False)

    def tearDown(self):
        """Clean up generated test data files after test completion."""
        if os.path.exists(self.test_csv_path):
            os.remove(self.test_csv_path)

    def test_load_data_success(self):
        """Ensure valid CSV data files are cleanly ingested and converted to datetime."""
        pipeline = TimeSeriesPipeline(self.test_csv_path)
        df = pipeline.load_data()
        
        self.assertEqual(len(df), 5)
        self.assertTrue(pd.api.types.is_datetime64_any_dtype(df['Date']))
        self.assertEqual(df['Price'].iloc[0], 18.50)

    def test_load_data_missing_file_error(self):
        """Verify the pipeline catches missing files and raises FileNotFoundError gracefully."""
        pipeline = TimeSeriesPipeline("data/raw/non_existent_file.csv")
        with self.assertRaises(FileNotFoundError):
            pipeline.load_data()

    def test_calculate_log_returns(self):
        """Verify the mathematical correctness of log return calculations."""
        pipeline = TimeSeriesPipeline(self.test_csv_path)
        pipeline.load_data()
        df = pipeline.calculate_log_returns()
        
        self.assertIn('LogReturn', df.columns)
        self.assertTrue(np.isnan(df['LogReturn'].iloc[0]))  # First element must be NaN due to diff()
        
        # Manual check: ln(18.45) - ln(18.50) approx -0.002706
        expected_diff = np.log(18.45) - np.log(18.50)
        self.assertAlmostEqual(df['LogReturn'].iloc[1], expected_diff, places=5)

    def test_uninitialized_data_error(self):
        """Ensure calls to calculations before loading data raise ValueError."""
        pipeline = TimeSeriesPipeline(self.test_csv_path)
        with self.assertRaises(ValueError):
            pipeline.calculate_log_returns()

if __name__ == '__main__':
    unittest.main()