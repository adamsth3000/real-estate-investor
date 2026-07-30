import os
from pathlib import Path

import requests
from dotenv import load_dotenv


class RepliersClient:

    def __init__(self):

        project_root = Path(__file__).resolve().parents[2]

        load_dotenv(project_root / ".env")

        self.api_key = os.getenv("REPLIERS_API_KEY")

        if not self.api_key:
            raise ValueError("REPLIERS_API_KEY not found.")

        self.base_url = "https://api.repliers.io"

        self.headers = {
            "REPLIERS-API-KEY": self.api_key,
            "Accept": "application/json"
        }

    def get_listings(self, page=1, results_per_page=100):

        url = f"{self.base_url}/listings"

        params = {
            "page": page,
            "resultsPerPage": results_per_page
        }

        response = requests.get(
            url,
            headers=self.headers,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        return response.json()

    def get_all_listings(self, results_per_page=100):

        print("\nDownloading listings...\n")

        response = self.get_listings(
            page=1,
            results_per_page=results_per_page
        )

        total_pages = response["numPages"]

        listings = response["listings"]

        print(f"Page 1 of {total_pages}")

        for page in range(2, total_pages + 1):

            print(f"Page {page} of {total_pages}")

            response = self.get_listings(
                page=page,
                results_per_page=results_per_page
            )

            listings.extend(response["listings"])

        print(f"\nDownloaded {len(listings)} total listings.\n")

        return listings