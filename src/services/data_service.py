import pandas as pd

from sqlalchemy import create_engine
from sqlalchemy import text

from config import DATABASE_URL
from config import DEFAULT_MAX_RESULTS


class DataService:

    def __init__(self):

        self.engine = create_engine(
            DATABASE_URL
        )

    def get_filter_options(self):
        """
        Returns values used to populate dashboard filters.
        """

        with self.engine.connect() as conn:

            cities = pd.read_sql(
                text("""
                    SELECT DISTINCT City
                    FROM listings
                    WHERE City IS NOT NULL
                    ORDER BY City
                """),
                conn
            )["City"].tolist()

            property_types = pd.read_sql(
                text("""
                    SELECT DISTINCT PropertyType
                    FROM listings
                    WHERE PropertyType IS NOT NULL
                    ORDER BY PropertyType
                """),
                conn
            )["PropertyType"].tolist()

            status = pd.read_sql(
                text("""
                    SELECT DISTINCT Status
                    FROM listings
                    WHERE Status IS NOT NULL
                    ORDER BY Status
                """),
                conn
            )["Status"].tolist()

            minimum_price = pd.read_sql(
                text("""
                    SELECT MIN(Price) AS Price
                    FROM listings
                """),
                conn
            ).iloc[0]["Price"]

            maximum_price = pd.read_sql(
                text("""
                    SELECT MAX(Price) AS Price
                    FROM listings
                """),
                conn
            ).iloc[0]["Price"]

        return {
            "cities": cities,
            "property_types": property_types,
            "status": status,
            "min_price": int(minimum_price),
            "max_price": int(maximum_price)
        }

    def get_listings(
        self,
        city=None,
        max_price=None,
        min_bedrooms=None,
        property_type=None,
        status=None,
        limit=DEFAULT_MAX_RESULTS
    ):
        """
        Loads listings directly from SQLite using server-side filtering.
        """

        sql = """
            SELECT *
            FROM listings
            WHERE 1=1
        """

        params = {}

        if city and city != "All":

            sql += """
                AND City = :city
            """

            params["city"] = city

        if max_price is not None:

            sql += """
                AND Price <= :max_price
            """

            params["max_price"] = max_price

        if min_bedrooms is not None:

            sql += """
                AND Bedrooms >= :min_bedrooms
            """

            params["min_bedrooms"] = min_bedrooms

        if property_type and property_type != "All":

            sql += """
                AND PropertyType = :property_type
            """

            params["property_type"] = property_type

        if status and status != "All":

            sql += """
                AND Status = :status
            """

            params["status"] = status

        sql += """
            ORDER BY Price DESC
            LIMIT :limit
        """

        params["limit"] = limit

        with self.engine.connect() as conn:

            df = pd.read_sql(
                text(sql),
                conn,
                params=params
            )

        return df