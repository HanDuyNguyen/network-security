import pymongo
from pymongo.errors import ConnectionFailure

# Connect to your local Docker container
MONGO_URL = "mongodb://localhost:27017/"

try:
    # Set a short 5-second timeout so it fails fast if Docker isn't running
    client = pymongo.MongoClient(MONGO_URL, serverSelectionTimeoutMS=5000)
    
    # Send a ping command to verify the server is alive
    client.admin.command("ping")
    print("✅ Successfully connected to local Docker MongoDB!")

    # Optional: Test writing and reading a sample document
    db = client["network_security_test"]
    collection = db["connection_check"]
    
    insert_result = collection.insert_one({"status": "ok", "source": "docker_test"})
    print(f"✅ Inserted test document with ID: {insert_result.inserted_id}")
    
    # Clean up the test database afterward
    client.drop_database("network_security_test")
    print("✅ Cleaned up test database.")

except ConnectionFailure as e:
    print(f"❌ Could not connect to MongoDB: {e}")
finally:
    client.close()
    