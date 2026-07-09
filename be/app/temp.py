import json
import time
import requests

FILE_PATH = "t.json"
API_URL = "http://127.0.0.1:8000/api/ingest"

MAX_RETRIES = 5
RETRY_DELAY = 2

# load list of emails
with open(FILE_PATH, "r", encoding="utf-8") as f:
    emails = json.load(f)

for email in emails:

    print(f"\nProcessing: {email['message_id']}")

    for attempt in range(1, MAX_RETRIES + 1):

        try:
            response = requests.post(API_URL, json=email)

            print(f"Attempt {attempt} -> Status {response.status_code}")

            if response.status_code in [200, 201]:
                print("Success")
                break

            else:
                print("Failed:")
                try:
                    print(response.json())
                except:
                    print(response.text)

        except Exception as e:
            print(f"Error: {e}")

        if attempt < MAX_RETRIES:
            print(f"Retrying in {RETRY_DELAY} sec...")
            time.sleep(RETRY_DELAY)
        else:
            print("Max retries reached.")