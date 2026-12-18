#Gemini connection code
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

question = input("Ask your question: ")

print("Sending question to Gemini...")

response = client.models.generate_content(
    model="gemini-3.1-flash-lite",
    contents=question
)

# print("Full response:", response)
print("AI Assistant:", response.text)

