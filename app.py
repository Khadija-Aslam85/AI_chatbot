from flask import Flask, request, jsonify, render_template
from google import genai

app = Flask(__name__)

import os
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY", "YOUR_API_KEY_HERE"))

# This list remembers the conversation
chat_history = []

@app.route('/chat')
def chat():
    try:
        # Get the message from the URL
        message = request.args.get('message')

        # Add user message to history
        chat_history.append({
            "role": "user",
            "parts": [{"text": message}]
        })

        # Send full history to Gemini
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=chat_history
        )

        # Get the reply
        reply = response.text

        # Add bot reply to history
        chat_history.append({
            "role": "model",
            "parts": [{"text": reply}]
        })

        # Save to file
        with open("history.txt", "a") as f:
            f.write(f"User: {message}\n")
            f.write(f"Bot: {reply}\n")
            f.write("---\n")

        # Return the reply
        return jsonify({
            "reply": reply,
            "history_length": len(chat_history)
        })

    except Exception as e:
        return jsonify({
            "reply": f"Sorry, something went wrong: {str(e)}"
        })

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)