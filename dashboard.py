import streamlit as st
import pandas as pd
import folium

from streamlit_folium import st_folium

from src.services.data_service import DataService

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Real Estate Investment Platform",
    page_icon="🏡",
    layout="wide"
)

st.title("🏡 Real Estate Investment Intelligence Platform")

# --------------------------------------------------
# Load Data
# --------------------------------------------------

try:
    df = DataService().get_listings()

except Exception as e:
    st.error(f"Database Error:\n\n{e}")
    st.stop()

# --------------------------------------------------
# Clean Column Names
# --------------------------------------------------

df.columns = [c.strip() for c in df.columns]

column_lookup = {
    c.lower(): c
    for c in df.columns
}

city_col = column_lookup.get("city")
price_col = column_lookup.get("price")
beds_col = column_lookup.get("bedrooms")
baths_col = column_lookup.get("bathrooms")
lat_col = column_lookup.get("latitude")
lon_col = column_lookup.get("longitude")
address_col = column_lookup.get("address")

filtered = df.copy()

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

st.sidebar.header("Search Filters")

# -------------------------
# City
# -------------------------

if city_col:

    cities = sorted(
        filtered[city_col].dropna().unique()
    )

    selected_city = st.sidebar.selectbox(
        "City",
        ["All"] + list(cities)
    )

    if selected_city != "All":

        filtered = filtered[
            filtered[city_col] == selected_city
        ]

# -------------------------
# Maximum Price
# -------------------------

if price_col:

    filtered[price_col] = pd.to_numeric(
        filtered[price_col],
        errors="coerce"
    )

    filtered = filtered.dropna(
        subset=[price_col]
    )

    minimum_price = int(filtered[price_col].min())
    maximum_price = int(filtered[price_col].max())

    selected_price = st.sidebar.slider(
        "Maximum Price",
        minimum_price,
        maximum_price,
        maximum_price
    )

    filtered = filtered[
        filtered[price_col] <= selected_price
    ]

# -------------------------
# Bedrooms
# -------------------------

if beds_col:

    bedrooms = sorted(
        filtered[beds_col].dropna().unique()
    )

    selected_beds = st.sidebar.selectbox(
        "Minimum Bedrooms",
        ["Any"] + list(bedrooms)
    )

    if selected_beds != "Any":

        filtered = filtered[
            filtered[beds_col] >= selected_beds
        ]

# --------------------------------------------------
# Dashboard Metrics
# --------------------------------------------------

st.subheader("Market Summary")

metric1, metric2, metric3 = st.columns(3)

metric1.metric(
    "Listings",
    len(filtered)
)

if price_col:

    metric2.metric(
        "Average Price",
        f"${filtered[price_col].mean():,.0f}"
    )

    metric3.metric(
        "Median Price",
        f"${filtered[price_col].median():,.0f}"
    )

st.divider()

# --------------------------------------------------
# Interactive Map
# --------------------------------------------------

st.subheader("🗺 Property Map")

if lat_col and lon_col:

    map_df = filtered.dropna(
        subset=[lat_col, lon_col]
    )

    if len(map_df) > 0:

        center_lat = map_df[lat_col].mean()
        center_lon = map_df[lon_col].mean()

        property_map = folium.Map(
            location=[
                center_lat,
                center_lon
            ],
            zoom_start=10
        )

        for _, row in map_df.iterrows():

            address = ""

            if address_col:
                address = row[address_col]

            price = ""

            if price_col:
                try:
                    price = f"${row[price_col]:,.0f}"
                except:
                    price = ""

            bedrooms = ""

            if beds_col:
                bedrooms = row[beds_col]

            bathrooms = ""

            if baths_col:
                bathrooms = row[baths_col]

            popup = f"""
            <b>{address}</b><br>
            {price}<br>
            Bedrooms: {bedrooms}<br>
            Bathrooms: {bathrooms}
            """

            folium.Marker(
                location=[
                    row[lat_col],
                    row[lon_col]
                ],
                popup=popup
            ).add_to(property_map)

        st_folium(
            property_map,
            width=None,
            height=650
        )

    else:

        st.info(
            "No listings with coordinates match the selected filters."
        )

else:

    st.warning(
        "Latitude and Longitude columns were not found."
    )

st.divider()

# --------------------------------------------------
# Listings Table
# --------------------------------------------------

st.subheader("Matching Listings")

st.dataframe(
    filtered,
    use_container_width=True,
    hide_index=True
)