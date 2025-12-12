from flask import Flask, request
import requests

app = Flask(__name__)

TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"  # ← یہاں اپنا bot token ڈالیں
BASE_URL = f"https://api.telegram.org/bot{TOKEN}"

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    chat_id = data.get('message', {}).get('chat', {}).get('id')
    text = data.get('message', {}).get('text')

    if chat_id and text:
        reply_text = f"آپ نے کہا: {text}"
        requests.post(f"{BASE_URL}/sendMessage", json={"chat_id": chat_id, "text": reply_text})

    return "OK", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
