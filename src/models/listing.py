from sqlalchemy import Column
from sqlalchemy import Float
from sqlalchemy import Integer
from sqlalchemy import String

from src.database.database import Base


class Listing(Base):

    __tablename__ = "listings"

    id = Column(Integer, primary_key=True)

    mls = Column(String)

    address = Column(String)

    city = Column(String)

    state = Column(String)

    zip_code = Column(String)

    price = Column(Float)

    bedrooms = Column(Integer)

    bathrooms = Column(Float)

    square_feet = Column(Float)

    latitude = Column(Float)

    longitude = Column(Float)

    property_type = Column(String)

    status = Column(String)

    year_built = Column(String)