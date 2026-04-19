from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import os

app = Flask(__name__)
CORS(app)

# API Key diambil dari environment variable (AMAN, tidak tertulis di file)
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

def chat_dengan_groq(pesan):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "llama3-8b-8192",
        "messages": [{"role": "user", "content": pesan}]
    }
    
    response = requests.post(url, headers=headers, json=data)
    hasil = response.json()
    balasan = hasil["choices"][0]["message"]["content"]
    return balasan

@app.route('/')
def home():
    return "🤖 API Chatbot 24 Jam! Server berjalan dengan baik."

@app.route('/chat', methods=['POST', 'OPTIONS'])
def chat():
    if request.method == 'OPTIONS':
        return '', 200
    
    data = request.get_json()
    pesan_user = data.get('pesan', '')
    
    if not pesan_user:
        return jsonify({'error': 'Pesan tidak boleh kosong'}), 400
    
    try:
        balasan = chat_dengan_groq(pesan_user)
        return jsonify({'success': True, 'balasan': balasan})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)