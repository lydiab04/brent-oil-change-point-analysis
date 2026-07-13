"""
Birhan Energies - Time Series Data Processing Module
Provides robust, error-handled loading and preprocessing operations for Brent Crude oil price data.
"""

import logging
import os
import numpy as np
import pandas as pd
from statsmodels.tsa.stattools import adfuller

# Configure Logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

class TimeSeriesPipeline:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.df = None

    def load_data(self) -> pd.DataFrame:
        """Loads Brent Crude Oil prices from a CSV file with robust error handling."""
        if not os.path.exists(self.file_path):
            logging.error(f"File not found at specified path: {self.file_path}")
            raise FileNotFoundError(f"Missing dataset file: {self.file_path}")
        
        try:
            logging.info("Attempting to load data...")
            # Enforce dayfirst parsing based on dataset specifications
            self.df = pd.read_csv(self.file_path)
            
            if 'Date' not in self.df.columns or 'Price' not in self.df.columns:
                raise ValueError("Dataset must contain both 'Date' and 'Price' fields.")
                
            self.df['Date'] = pd.to_datetime(self.df['Date'], dayfirst=True)
            self.df = self.df.sort_values('Date').reset_index(drop=True)
            logging.info(f"Successfully loaded {len(self.df)} records.")
            return self.df
            
        except Exception as e:
            logging.error(f"Failed to process CSV structure: {str(e)}")
            raise

    def calculate_log_returns(self) -> pd.DataFrame:
        """Computes log returns to stabilize variance for time series modeling."""
        if self.df is None:
            raise ValueError("Data not loaded. Call load_data() before transforming fields.")
        
        try:
            logging.info("Calculating log returns...")
            self.df['LogReturn'] = np.log(self.df['Price']).diff()
            return self.df
        except Exception as e:
            logging.error(f"Error computing mathematical transformations: {str(e)}")
            raise

    def run_stationarity_test(self, column: str) -> dict:
        """Executes an Augmented Dickey-Fuller test with structured dictionary metrics output."""
        if self.df is None or column not in self.df.columns:
            raise ValueError(f"Target column '{column}' missing or data uninitialized.")
            
        clean_series = self.df[column].dropna()
        
        try:
            logging.info(f"Running Augmented Dickey-Fuller Test on target: {column}")
            result = adfuller(clean_series)
            metrics = {
                "ADF_Statistic": result[0],
                "p_value": result[1],
                "Is_Stationary": bool(result[1] < 0.05),
                "Critical_Values": result[4]
            }
            return metrics
        except Exception as e:
            logging.error(f"Statistical computation engine failure: {str(e)}")
            raise