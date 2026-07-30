"""
Application Configuration
"""

# ------------------------
# Database
# ------------------------

DATABASE_URL = "sqlite:///data/listings.db"

# ------------------------
# Dashboard
# ------------------------

DEFAULT_CITY = "All"

DEFAULT_MAX_RESULTS = 1000

# ------------------------
# Map
# ------------------------

DEFAULT_MAP_CENTER = (
    42.3601,
    -71.0589
)

DEFAULT_MAP_ZOOM = 9

MAX_MAP_MARKERS = 500

MAP_HEIGHT = 650