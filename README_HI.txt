GURVEX AI — मुफ्त-स्तर वाला शुरुआती प्रोजेक्ट

इस संस्करण में OpenAI की जगह Google Gemini API इस्तेमाल की गई है।
Gemini API का Free Tier उपलब्ध है, लेकिन मॉडल/अनुरोधों की सीमा लागू होती है और Google इसे बदल सकता है।

मुख्य सुविधाएँ:
- PDF अपलोड और AI से विश्लेषण
- अध्याय के विषय/लेसन बनाना
- हिंदी में शिक्षक का पाठ और डिवाइस की हिंदी आवाज
- पढ़ाते समय वाक्य हाइलाइट
- Objective MCQ और Subjective प्रश्न-उत्तर
- रिवीजन सूची

खर्च और सीमाएँ:
1) Google AI Studio में उपलब्ध Free Tier API key से शुरुआत की जा सकती है; भुगतान वाला प्लान चुनना जरूरी नहीं।
2) Free Tier की दैनिक/मिनटवार सीमाएँ हो सकती हैं। सीमा पूरी होने पर कुछ समय बाद फिर कोशिश करें।
3) Google के Free Tier में भेजी गई सामग्री Google के उत्पादों को बेहतर बनाने के लिए उपयोग हो सकती है। निजी/गोपनीय PDF अपलोड न करें।
4) PDF अधिकतम 18 MB रखें।
5) Render का Free Web Service 15 मिनट निष्क्रिय रहने पर सो जाता है; अगली बार खुलने में लगभग एक मिनट लग सकता है। इसकी फाइलें स्थायी रूप से सुरक्षित रखने के लिए नहीं हैं।
6) किसी भी स्क्रीन पर भुगतान/कार्ड/Upgrade माँगा जाए तो उसे न चुनें।

फोन से ऑनलाइन चलाने के लिए (कंप्यूटर जरूरी नहीं):
1) ZIP को GitHub पर अपने नए repository में अपलोड करें।
2) Render पर GitHub repository connect करके Free Web Service deploy करें।
3) Render के Environment में GEMINI_API_KEY जोड़ें।
4) Google AI Studio से API key बनाते समय केवल उपलब्ध Free Tier का उपयोग करें; billing enable न करें।
5) Deploy होने के बाद Render का HTTPS URL खुलेगा।

Android पर:
- पहले Chrome में HTTPS URL खोलकर ⋮ > Add to Home screen से ऐप जैसा शॉर्टकट बना सकते हैं।
- यह APK नहीं है। APK बनाने के लिए live HTTPS URL तैयार होने के बाद अलग Android packaging चरण करना होगा।

स्थानीय कंप्यूटर पर चलाने के लिए:
1) Python 3.10+ इंस्टॉल करें।
2) pip install -r requirements.txt
3) .env.example की कॉपी बनाकर .env नाम दें और GEMINI_API_KEY भरें।
4) uvicorn main:app --host 0.0.0.0 --port 8000
5) http://127.0.0.1:8000 खोलें।
