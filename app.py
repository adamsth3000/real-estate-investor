from pathlib import Path

from sqlalchemy import create_engine

from src.api.repliers_client import RepliersClient
from src.mapping.map_builder import MapBuilder
from src.services.listing_service import ListingService


def main():

    print("\nDownloading listings...\n")

    client = RepliersClient()

    listings = client.get_all_listings()

    df = ListingService.listings_to_dataframe(listings)

    db_path = Path("data") / "listings.db"

    engine = create_engine(f"sqlite:///{db_path}")

    df.to_sql(
        "listings",
        engine,
        if_exists="replace",
        index=False
    )

    print(f"\nSaved {len(df)} listings to SQLite.")

    builder = MapBuilder()
    builder.build_map()


if __name__ == "__main__":
    main()