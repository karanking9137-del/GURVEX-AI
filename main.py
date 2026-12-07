import os, json, re, tempfile
from pathlib import Path
from typing import Any
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from google import genai
from dotenv import load_dotenv

load_dotenv()

APP_DIR = Path(__file__).parent
MAX_PDF_MB = 18
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

app = FastAPI(title="GURVEX AI")

app.mount("/static", StaticFiles(directory=APP_DIR / "static"), name="static")

@app.get("/")
def home():
    return FileResponse(APP_DIR / "static" / "index.html")

def extract_json(text: str) -> dict[str, Any]:
    text = text.strip()
    text = re.sub(r"^```(?:json)?\s*", "", text)
    text = re.sub(r"\s*```$", "", text)
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start >= 0 and end > start:
            return json.loads(text[start:end+1])
        raise

@app.post("/api/analyze")
async def analyze_pdf(file: UploadFile = File(...)):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(400, "कृपया PDF फाइल अपलोड करें।")
    data = await file.read()
    if len(data) > MAX_PDF_MB * 1024 * 1024:
        raise HTTPException(413, f"PDF {MAX_PDF_MB} MB से छोटी होनी चाहिए।")
    if not data.startswith(b"%PDF"):
        raise HTTPException(400, "यह सही PDF फाइल नहीं लगती।")

    try:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise HTTPException(503, "सर्वर पर Gemini API key सेट नहीं है।")
        client = genai.Client(api_key=api_key)

        prompt = """
तुम 'विद्या गुरु' नाम के अनुभवी, धैर्यवान हिंदी माध्यम शिक्षक हो।
अपलोड की गई PDF को ध्यान से पढ़ो। केवल PDF में उपलब्ध जानकारी पर आधारित रहो।
यदि PDF स्कैन/चित्र है या पाठ अस्पष्ट है तो अनुमान मत लगाओ; स्पष्ट बताओ।
विद्यार्थी को पढ़ाने के लिए वैध JSON लौटाओ, कोई Markdown या अतिरिक्त टेक्स्ट नहीं।

JSON का ढाँचा:
{
 "book_title":"पुस्तक/अध्याय का सही नाम, यदि पहचाना जा सके",
 "chapter_title":"अध्याय का नाम",
 "overview":"अध्याय का सरल परिचय",
 "lessons":[
  {
   "title":"छोटा विषय शीर्षक",
   "source_note":"PDF के किस पेज/भाग से, यदि पहचाना जा सके",
   "teaching_text":"ऐसा विस्तृत, सरल और स्वाभाविक हिंदी पाठ जिसे शिक्षक बोलकर पढ़ा सके। परिभाषाएँ, घटनाएँ, कारण, परिणाम और उदाहरण समझाओ।",
   "key_points":["मुख्य बिंदु"],
   "important_questions":[{"question":"प्रश्न","answer":"पूरा परीक्षा-योग्य उत्तर","importance":"महत्वपूर्ण"}]
  }
 ],
 "objective_questions":[{"question":"प्रश्न","options":["विकल्प 1","विकल्प 2","विकल्प 3","विकल्प 4"],"answer_index":0,"explanation":"कारण"}],
 "subjective_questions":[{"question":"प्रश्न","answer":"पूरा परीक्षा-योग्य उत्तर","marks":"3/5"}],
 "revision":["त्वरित रिवीजन बिंदु"]
}

निर्देश:
- PDF की सामग्री के क्रम में सभी पहचाने गए मुख्य विषय शामिल करो; अध्याय छोटा हो तो कम lessons रखो, अनावश्यक रूप से सामग्री मत गढ़ो।
- teaching_text को पढ़ाने योग्य विस्तार से लिखो, केवल सारांश नहीं।
- महत्वपूर्ण प्रश्नों को PDF की सामग्री से बनाओ। किसी प्रश्न के बार-बार परीक्षा में आने का प्रमाण PDF में न हो तो उसे 'बार-बार पूछा गया' मत कहो; उसे 'संभावित महत्वपूर्ण' कहो।
- 12 तक objective questions और 8 तक subjective questions बनाओ, जितने विषय-वस्तु से उचित हों।
- उत्तर हिंदी में, सरल भाषा में हों।
"""
        response = client.models.generate_content(
            model=MODEL,
            contents=[
                prompt,
                {"mime_type": "application/pdf", "data": data}
            ],
            config={"response_mime_type": "application/json"}
        )
        result = extract_json(response.text or "{}")
        result["source_filename"] = file.filename
        result["model_used"] = MODEL
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, f"AI विश्लेषण पूरा नहीं हुआ: {str(e)}")

@app.get("/manifest.webmanifest")
def manifest():
    return FileResponse(APP_DIR / "static" / "manifest.webmanifest", media_type="application/manifest+json")

@app.get("/sw.js")
def service_worker():
    return FileResponse(APP_DIR / "static" / "sw.js", media_type="application/javascript")

@app.get("/api/health")
def health():
    return {"ok": True, "model": MODEL}
