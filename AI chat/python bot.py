from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from groq import Groq
import os

app = Flask(__name__, static_folder='static')
CORS(app)

GROQAPIKEY = "YOUR_GROQ_API_KEY"
SYSTEMPROMPT = "You are a kind, empathetic therapist..."

groq = Groq(api_key=GROQAPIKEY)

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json()
    messages = data.get("messages", [])
    if not messages or messages[0]['role'] != "system":
        messages = [{"role": "system", "content": SYSTEMPROMPT}] + messages
    resp = groq.chat.completions.create(
        messages=messages,
        model="llama-3-1-8b-instant",
        temperature=0.7,
        max_tokens=512,
        stream=False
    )
    answer = resp.choices[0].message.content
    return jsonify({"reply": answer})

@app.route('/chatbot')
def serve_chatbot():
    return send_from_directory('static', 'index.html')

@app.route('/')
def serve_home():
    return """
    <html>
    <head><title>My Webpage</title></head>
    <body>
        <h1>Welcome to my website!</h1>
        <button onclick="window.location.href='/chatbot';" style="font-size:1.4em;padding:8px 22px;">Go to AI Chatbot</button>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(port=5000, debug=True)
