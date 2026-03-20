import vertexai
from vertexai.generative_models import GenerativeModel
from dotenv import load_dotenv
import os

load_dotenv()

vertexai.init(
    project=os.getenv("GOOGLE_CLOUD_PROJECT"),
    location="us-central1"
)

model = GenerativeModel("gemini-2.5-flash")

response = model.generate_content(
    "You are a procurement risk analyst. Summarize the top 3 risks in this supplier contract clause: 'Pricing shall be fixed for 12 months, after which Supplier may adjust pricing with 30 days written notice. Adjustments shall not exceed 8% annually unless mutually agreed. Force majeure events may result in immediate price adjustments without limit.'"
)

print(response.text)