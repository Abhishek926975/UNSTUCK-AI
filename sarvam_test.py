
import os
from dotenv import load_dotenv
from sarvamai import SarvamAI

load_dotenv()

api_key = os.getenv("SARVAM_API_KEY")

if not api_key:
    raise ValueError("SARVAM_API_KEY not found in .env")

client = SarvamAI(api_subscription_key=api_key.strip())

print("Connecting to Sarvam AI...")

response = client.chat.completions_v2(
    model="sarvam-105b-conversations",
    messages=[
        {
            "role": "system",
            "content": "You are UNSTUCK AI, a productivity assistant that helps users turn goals into action."
        },
        {
            "role": "user",
            "content": "Give me three small steps to start my assignment."
        }
    ],
    max_tokens=512
)

print("\nUNSTUCK AI RESPONSE:")
print(response.choices[0].message.content)

print("\nSarvam connection successful!")
