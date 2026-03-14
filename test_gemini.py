from google import genai

# Put your API key here
client = genai.Client(api_key="AIzaSyCuKxN-DU3D16sEsrnwzNr6YwosdwZvkqI")

# Send a message to the AI
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="What is Python programming in simple words"
)

# Print the reply
print(response.text)
