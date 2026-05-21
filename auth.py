import json
import os

from google_auth_oauthlib.flow import InstalledAppFlow

# Define the scopes (permissions) your app needs.
# This one allows read-only access to Gmail.
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


def get_credentials():
    """Authenticate using credentials.json and save token.json."""
    flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
    # This opens the browser for you to authorize the app.
    creds = flow.run_local_server(port=0)

    # Save the credentials for the next run as token.json
    with open("token.json", "w") as token:
        token.write(creds.to_json())
    print("Success! token.json has been saved.")
    return creds


if __name__ == "__main__":
    get_credentials()
