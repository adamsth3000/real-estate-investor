import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("REPLIERS_API_KEY")

BASE_URL = "https://api.repliers.io"

headers = {
    "REPLIERS-API-KEY": API_KEY
}