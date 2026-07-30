import pandas as pd


class ListingService:

    @staticmethod
    def listings_to_dataframe(listings):

        records = []

        for listing in listings:

            address = listing.get("address", {})
            details = listing.get("details", {})
            location = listing.get("map", {})

            records.append({

                "MLS": listing.get("mlsNumber"),

                "Price": listing.get("listPrice"),

                "Status": listing.get("standardStatus"),

                "Address": (
                    f"{address.get('streetNumber','')} "
                    f"{address.get('streetName','')} "
                    f"{address.get('streetSuffix','')}"
                ).strip(),

                "City": address.get("city"),

                "State": address.get("state"),

                "Zip": address.get("zip"),

                "Latitude": location.get("latitude"),

                "Longitude": location.get("longitude"),

                "Bedrooms": details.get("numBedrooms"),

                "Bathrooms": details.get("numBathrooms"),

                "SquareFeet": details.get("sqft"),

                "YearBuilt": details.get("yearBuilt"),

                "PropertyType": details.get("propertyType")

            })

        return pd.DataFrame(records)