from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter:
    """CRUD operations for the Animal collection in MongoDB."""

    def __init__(self, username="aacuser", password="12345"):
        """
        Initialize the MongoDB client and connect to the aac database.
        """
        self.client = MongoClient(
            f"mongodb://{username}:{password}@localhost:27017/aac?authSource=admin"
        )
        self.database = self.client["aac"]
        self.collection = self.database["animals"]

    def create(self, data):
        """
        Insert a document into the animals collection.
        Returns True if successful, otherwise False.
        """
        if data is not None:
            try:
                self.collection.insert_one(data)
                return True
            except PyMongoError:
                return False
        return False

    def read(self, query):
        """
        Query documents from the animals collection.
        Returns a list of matching documents if successful,
        otherwise an empty list.
        """
        if query is not None:
            try:
                cursor = self.collection.find(query)
                return list(cursor)
            except PyMongoError:
                return []
        return []

    def update(self, query, update_data):
        """
        Update matching documents in the animals collection.
        Returns the number of modified documents.
        """
        if query is not None and update_data is not None:
            try:
                result = self.collection.update_many(query, {"$set": update_data})
                return result.modified_count
            except PyMongoError:
                return 0
        return 0

    def delete(self, query):
        """
        Delete matching documents from the animals collection.
        Returns the number of deleted documents.
        """
        if query is not None:
            try:
                result = self.collection.delete_many(query)
                return result.deleted_count
            except PyMongoError:
                return 0
        return 0