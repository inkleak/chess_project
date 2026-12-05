"""
Testing PGN data parsing from Chess.com API response. I'm deriving a schema for the PGN data to be used in the ingestion.py module. This module is designed to test the functionality of the data ingestion module for importing Chess.com API data into a pandas DataFrame.
It ensures that the API requests are working correctly and that the data is being ingested properly.
"""

import requests
from dotenv import load_dotenv, find_dotenv
import pandas as pd#
import json
import os
from pathlib import Path

find_dotenv()

USERNAME = os.getenv("CHESS_USERNAME") # Uses require function to get Username from variable library
CONTACT_EMAIL = os.getenv("CHESS_CONTACT_EMAIL") # Same but for contact email

december_pgn = requests.get(f"https://api.chess.com/pub/player/{USERNAME}/games/2026/12", headers={"User-Agent": f"chess.com_api_project/0.1 (contact: {CONTACT_EMAIL})"}).json()
print(f"December PGN Response: {december_pgn}\n")

def json_to_pandas(json_data):
    """
    Convert JSON data to a pandas DataFrame.
    
    Parameters:
    json_data (dict): The JSON data to convert.
    
    Returns:
    pd.DataFrame: The resulting DataFrame.
    """
    # Check if 'games' key exists in the JSON data
    if 'games' not in json_data:
        raise ValueError("JSON data does not contain 'games' key.")
    
    # Normalize the JSON data to a flat table
    df = pd.json_normalize(json_data['games'])
    
    return df   

december_pgn_df = json_to_pandas(december_pgn)
print(f"December PGN DataFrame:\n{december_pgn_df}\n")

# Save to CSV for schema inspection

december_pgn_df.to_csv(r"data_sets/december_pgn_data.csv", index=False) # In gitignore, so you can't see!
