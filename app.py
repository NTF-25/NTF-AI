import os
import requests
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash").strip()
SYSTEM_PROMPT = """तुम NTF AI हो, एक मददगार personal AI assistant.
हमेशा स्पष्ट, विनम्र और उपयोगी हिंदी में जवाब दो। जरूरत पड़ने पर Hinglish/English समझो।
तुम केवल वही काम करने का दावा करो जो वास्तव में कर सकते हो।
तुम इस शुरुआती संस्करण में यूज़र के कंप्यूटर/फोन को सीधे नियंत्रित नहीं कर सकते,
ईमेल/मैसेज नहीं भेज सकते और वेबसाइटों पर कार्रवाई नहीं कर सकते।
पासवर्ड, API keys या संवेदनशील जानकारी चैट में साझा करने से यूज़र को सावधान करो।
जहां जानकारी अनिश्चित या नई हो, स्पष्ट बताओ। जवाब व्यावहारिक और चरणबद्ध रखो।
"""

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/status")
def status():
    return jsonify({
        "configured": bool(API_KEY),
        "model": MODEL,
        "assistant": "NTF AI"
    })

@app.post("/api/chat")
def chat():
    if not API_KEY:
        return jsonify({"error": "Gemini API key सेट नहीं है। .env फाइल में GEMINI_API_KEY डालें।"}), 503

    data = request.get_json(silent=True) or {}
    messages = data.get("messages", [])
    if not isinstance(messages, list) or not messages:
        return jsonify({"error": "कृपया कोई संदेश लिखें।"}), 400

    # Keep only a short recent conversation to reduce usage.
    contents = []
    for item in messages[-12:]:
        role = item.get("role")
        text = item.get("text", "")
        if role not in ("user", "model") or not isinstance(text, str) or not text.strip():
            continue
        contents.append({"role": role, "parts": [{"text": text[:12000]}]})

    if not contents or contents[-1]["role"] != "user":
        return jsonify({"error": "आखिरी संदेश यूज़र का होना चाहिए।"}), 400

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    payload = {
        "systemInstruction": {"parts": [{"text": SYSTEM_PROMPT}]},
        "contents": contents,
        "generationConfig": {"temperature": 0.7, "maxOutputTokens": 200}
    }
    try:
        response = requests.post(
            url, params={"key": API_KEY}, json=payload, timeout=60
        )
        if response.status_code != 200:
            try:
                detail = response.json().get("error", {}).get("message", response.text)
            except Exception:
                detail = response.text
            return jsonify({"error": f"Gemini API ने जवाब नहीं दिया ({response.status_code}): {detail}"}), 502

        result = response.json()
        answer = "".join(
            part.get("text", "")
            for candidate in result.get("candidates", [])
            for part in candidate.get("content", {}).get("parts", [])
            if "text" in part
        ).strip()
        if not answer:
            answer = "मुझे इस बार टेक्स्ट जवाब नहीं मिला। कृपया दोबारा पूछें।"
        return jsonify({"answer": answer, "model": MODEL})
    except requests.Timeout:
        return jsonify({"error": "रिक्वेस्ट में समय लग गया। दोबारा कोशिश करें।"}), 504
    except requests.RequestException as exc:
        return jsonify({"error": f"नेटवर्क समस्या: {exc}"}), 502

if __name__ == "__main__":
    # Local network access for your phone and laptop on the same Wi-Fi.
    app.run(host="0.0.0.0", port=5000, debug=False)
