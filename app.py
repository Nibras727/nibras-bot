import os
from flask import Flask, request
import requests

app = Flask(__name__)

# --- بياناتك الخاصة التي زودتني بها ---
TELEGRAM_TOKEN = '8511144865:AAGQHMDmQUYhGIGLuo28RTq-WvHsXIpASac'
CHAT_ID = '1515222588' 

def send_telegram_message(message):
    """وظيفة إرسال الرسالة إلى تليجرام"""
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "HTML"
    }
    try:
        response = requests.post(url, json=payload)
        return response.json()
    except Exception as e:
        print(f"Error sending to Telegram: {e}")
        return None

@app.route('/webhook', methods=['POST'])
def webhook():
    """المسار الذي سيستقبل التنبيهات من TradingView"""
    # استلام البيانات من TradingView
    data = request.data.decode('utf-8')
    
    if data:
        # تنسيق الرسالة بشكل جميل قبل الإرسال
        formatted_message = f"🚀 <b>تنبيه من استراتيجية نيبراس:</b>\n\n{data}"
        send_telegram_message(formatted_message)
        print("Signal sent to Telegram successfully!")
    
    return "OK", 200

if __name__ == '__main__':
    # تشغيل السيرفر على بورت 10000 (مناسب لخدمات الاستضافة المجانية)
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)