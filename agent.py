from openai import OpenAI
import os
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_messages(role):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Write a LinkedIn connection message and follow-up for a {role}"
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content