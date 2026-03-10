import os
import plivo

# Load credentials from environment variables
auth_id = os.environ.get('PLIVO_AUTH_ID')
auth_token = os.environ.get('PLIVO_AUTH_TOKEN')
FROM_NUMBER = os.environ.get('PLIVO_SOURCE_NUMBER') 
TO_NUMBER = os.environ.get('TARGET_PHONE_NUMBER')   


ANSWER_URL = ""

print(f"Initiating call from {FROM_NUMBER} to {TO_NUMBER}...")
print(f"Webhook URL set to: {ANSWER_URL}")

client = plivo.RestClient(auth_id, auth_token)

try:
    response = client.calls.create(
        from_=FROM_NUMBER,
        to_=TO_NUMBER,
        answer_url=ANSWER_URL,
        answer_method='POST',
    )
    print(f"✅ Call initiated successfully!")
    print(f"Call UUID: {response.request_uuid}")
except plivo.exceptions.PlivoRestError as e:
    print(f"❌ Error initiating call: {e}")