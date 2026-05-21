import json

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials

# Load token.json
with open("token.json", "r") as f:
    creds_data = json.load(f)
    creds = Credentials.from_authorized_user_info(creds_data)
# Test the token is valid
if creds.valid:
    print("✅ Token is valid - Gmail API ready to use")
else:
    print("❌ Token needs refresh")
