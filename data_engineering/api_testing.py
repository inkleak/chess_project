"""
Testing Chess.com API requesting for ingestion.py module. This module is designed to test the functionality of the data ingestion module for importing Chess.com API data into a pandas DataFrame. 
It ensures that the API requests are working correctly and that the data is being ingested properly,
following DE principles and best practices such as modularity, reusability, idempotency, and maintainability.

"""

import requests
import pandas 
import json
import logger
import os
from dotenv import load_dotenv, find_dotenv

load_dotenv() #Load environment variables from .env file, this is in .gitignore to avoid exposing sensitive information like API keys or credentials in version control.

def require(name: str) -> str:
    value = os.getenv(name) 
    if value is None:
        raise ValueError(f"Environment variable '{name}' is not set.")
    return value

USERNAME = require("CHESS_USERNAME") # Uses require function to get Username from variable library
CONTACT_EMAIL = require("CHESS_CONTACT_EMAIL") # Same but for contact email

headers = {"User-Agent": "chess.com_api_project/0.1 (contact: {CONTACT_EMAIL})"} # Headers for the API request

response_codes = {
    200: "OK",
    400: "Bad Request",
    401: "Unauthorized",
    403: "Forbidden",
    404: "Not Found",
    500: "Internal Server Error"
}


response = requests.get(f"https://api.chess.com/pub/player/{USERNAME}", headers=headers)

print(f"Response Code: {response.status_code} - {response_codes.get(response.status_code, 'Unknown Status Code\n')}")
print(response.text)

print(f"\n JSON Format: \n {response.json()}")

"""
API Testing seems to work! If you are using this yourself, make sure to set your own CHESS_USERNAME and CHESS_CONTACT_EMAIL in the .env file.

"""

    