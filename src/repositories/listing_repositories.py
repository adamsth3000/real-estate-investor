from src.database.database import SessionLocal
from src.models.listing import Listing


class ListingRepository:

    def __init__(self):
        self.session = SessionLocal()

    def save_all(self, listings):

        self.session.query(Listing).delete()

        for listing in listings:
            self.session.add(listing)

        self.session.commit()

    def count(self):
        return self.session.query(Listing).count()

    def all(self):
        return self.session.query(Listing).all()

    def close(self):
        self.session.close()