import os

from dotenv import load_dotenv

# Load the .env file
load_dotenv()

# Read from environment
api_key = os.environ.get("API_KEY")
databaseN = os.environ.get("DATABASE_NAME", "default.db")
databaseU = os.environ.get("DATABASE_URL")
debug = os.environ.get("DEBUG")


print(f"Using database name: {databaseN}")
print(f"Using database url: {databaseU}")
print(f"API Key: {api_key}")
print(f"Debug mode: {debug}")

# Method 1: Get with default
# api_key = os.environ.get("API_KEY", "demo-key")

# Method 2: Check if exists
# if "API_KEY" in os.environ:
#     api_key = os.environ["API_KEY"]
# else:
#     print("No API key found")

# Method 3: Will crash if not found
# api_key = os.environ["API_KEY"]  # KeyError if missing!
