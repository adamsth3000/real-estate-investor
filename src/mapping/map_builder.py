from pathlib import Path

import folium
from folium.plugins import MarkerCluster
from sqlalchemy import text

from src.database.database import engine


class MapBuilder:

    def build_map(self):

        # Load listings from SQLite
        with engine.connect() as conn:
            rows = conn.execute(text("""
                SELECT
                    MLS,
                    Address,
                    City,
                    State,
                    Price,
                    Bedrooms,
                    Bathrooms,
                    SquareFeet,
                    Latitude,
                    Longitude
                FROM listings
                WHERE Latitude IS NOT NULL
                  AND Longitude IS NOT NULL
            """)).fetchall()

        if len(rows) == 0:
            raise Exception("No listings found in the database.")

        # Center the map on the first listing
        first = rows[0]

        property_map = folium.Map(
            location=[first.Latitude, first.Longitude],
            zoom_start=10
        )

        cluster = MarkerCluster().add_to(property_map)

        for row in rows:

            popup = f"""
            <b>{row.Address}</b><br>
            {row.City}, {row.State}<br><br>

            <b>Price:</b> ${row.Price:,.0f}<br>
            <b>Bedrooms:</b> {row.Bedrooms}<br>
            <b>Bathrooms:</b> {row.Bathrooms}<br>
            <b>Square Feet:</b> {row.SquareFeet}<br>
            <b>MLS:</b> {row.MLS}
            """

            folium.Marker(
                [row.Latitude, row.Longitude],
                popup=popup,
                tooltip=f"${row.Price:,.0f}"
            ).add_to(cluster)

        output_dir = Path("maps")
        output_dir.mkdir(exist_ok=True)

        output_file = output_dir / "listings_map.html"

        property_map.save(output_file)

        print(f"\nMap saved to:\n{output_file.resolve()}")