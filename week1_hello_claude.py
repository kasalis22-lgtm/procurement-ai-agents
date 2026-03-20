# Claude output: highly structured, severity-rated, actionable for Category Managers

import anthropic
from dotenv import load_dotenv
import os

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

message = client.messages.create(
    model="claude-opus-4-6",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": "You are a procurement risk analyst. Summarize the top 3 risks in this supplier contract clause: 'Pricing shall be fixed for 12 months, after which Supplier may adjust pricing with 30 days written notice. Adjustments shall not exceed 8% annually unless mutually agreed. Force majeure events may result in immediate price adjustments without limit.'"
        }
    ]
)

print(message.content[0].text)