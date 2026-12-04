"""
 Data ingestion module for importing Chess.com API data into a pandas DataFrame
 obeying DE principles and best practices such as modularity, reusability, idempotency, and maintainability.
 Not sure how far I'll take this, looking to have some fun with it and learn some new things along the way!
"""
# Import necessary libraries

import pandas as pd
import numpy as np
import requests 
import json
import os
import re
import sys
import logging
import sys

