NTF AI — सेटअप गाइड (Windows + Android)

जरूरी:
- Windows 10/11 या compatible PC
- Python 3.10 या नया
- इंटरनेट कनेक्शन
- Google AI Studio की Gemini API key
- API का Free Tier उपलब्धता/मॉडल/कोटा अकाउंट और क्षेत्र के अनुसार बदल सकता है।

1) Python इंस्टॉल करें
   https://www.python.org/downloads/
   इंस्टॉल करते समय "Add Python to PATH" टिक करें।

2) API Key बनाएं
   https://aistudio.google.com/app/apikey
   Google account से लॉगिन करके API key बनाएं।
   Key किसी को न भेजें और GitHub/public जगह पर अपलोड न करें।

3) इस ZIP को Extract करें।
   ntf_ai फोल्डर खोलें।
   ".env.example" की कॉपी बनाकर उसका नाम ".env" रखें।
   .env को Notepad में खोलें और GEMINI_API_KEY= के बाद अपनी key पेस्ट करें।
   GEMINI_MODEL में जरूरत हो तो AI Studio में उपलब्ध free model का नाम रखें।
   API key के आगे/पीछे quotes न लगाएं।

4) Windows में फोल्डर के अंदर Command Prompt खोलें और चलाएं:
   py -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   py app.py

5) लैपटॉप पर खोलें:
   http://127.0.0.1:5000

6) मोबाइल पर चलाना:
   मोबाइल और लैपटॉप एक ही Wi-Fi से जोड़ें।
   लैपटॉप में Command Prompt पर ipconfig चलाएं।
   Wi-Fi adapter के IPv4 Address को देखें, जैसे 192.168.1.5
   मोबाइल Chrome में खोलें: http://192.168.1.5:5000
   Windows Firewall पूछे तो केवल Private network पर Python को अनुमति दें।
   Chrome menu > Add to Home screen से मोबाइल पर ऐप जैसा शॉर्टकट बना सकते हैं।

7) बंद करने के लिए Command Prompt में Ctrl+C दबाएं।

समस्या समाधान:
- "API key सेट नहीं": .env का नाम सही है? .env.example.txt न रह गया हो।
- 400/404 model error: AI Studio में उपलब्ध model name GEMINI_MODEL में लिखें।
- 429: free quota/rate limit पूरी; कुछ देर बाद प्रयास करें।
- मोबाइल पर पेज नहीं खुलता: दोनों एक Wi-Fi पर हों, सही IPv4 लें, Firewall Private network अनुमति जांचें।
- माइक्रोफोन: Chrome में microphone permission दें। Speech-to-text browser पर निर्भर है।
- AI API उपयोग के लिए इंटरनेट जरूरी है। Offline AI इस संस्करण में शामिल नहीं।

सुरक्षा और सीमाएं:
- यह शुरुआती सुरक्षित चैट असिस्टेंट है। यह अभी अपने आप PC/फोन पर क्लिक, फाइल डिलीट,
  WhatsApp भेजना, ईमेल भेजना या OBS नियंत्रित नहीं करता।
- API key केवल server की .env फाइल में रहती है; इसे frontend में न डालें।
- इसे सीधे सार्वजनिक इंटरनेट पर बिना login/security के expose न करें।
- Free tier की limits और उपलब्ध models बदल सकते हैं; AI Studio में वर्तमान स्थिति देखें।
