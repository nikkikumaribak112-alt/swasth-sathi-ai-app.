cat << 'EOF' > main.py
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI(title="Swasthya Saathi AI")
app.mount("/static", StaticFiles(directory="static"), name="static")

class Question(BaseModel):
    text: str
    language: str = "hi"

@app.get("/")
def home():
    return FileResponse("static/index.html")

@app.post("/ask")
def ask(q: Question):
    text = q.text.lower().strip()
    urgent_words = ["सीने में दर्द", "सांस नहीं", "बेहोश", "खून", "severe chest pain",
                    "difficulty breathing", "unconscious", "heavy bleeding"]
    if any(word in text for word in urgent_words):
        answer_hi = ("यह आपात स्थिति हो सकती है। कृपया तुरंत स्थानीय आपातकालीन सेवा "
                     "या नजदीकी अस्पताल से मदद लें। अकेले न रहें।")
        answer_en = ("This may be an emergency. Please contact local emergency services "
                     "or go to the nearest hospital now. Do not stay alone.")
    elif any(word in text for word in ["बुखार", "fever", "ताप"]):
        answer_hi = ("बुखार के कई कारण हो सकते हैं। आराम करें और पर्याप्त तरल लें। "
                     "तापमान और लक्षणों पर ध्यान दें। बुखार बना रहे, बढ़े या चिंता हो "
                     "तो डॉक्टर से सलाह लें।")
        answer_en = ("Fever can have many causes. Rest and drink enough fluids. "
                     "Monitor your temperature and symptoms. If it persists, worsens, "
                     "or concerns you, consult a healthcare professional.")
    elif any(word in text for word in ["खांसी", "cough"]):
        answer_hi = ("खांसी के कई कारण हो सकते हैं। पानी पीते रहें और धुएँ से बचें। "
                     "सांस लेने में परेशानी, तेज बुखार या लक्षण बिगड़ने पर डॉक्टर से मिलें।")
        answer_en = ("Cough can have many causes. Stay hydrated and avoid smoke. "
                     "Seek medical advice if breathing becomes difficult, fever is high, "
                     "or symptoms worsen.")
    elif any(word in text for word in ["सिर दर्द", "headache", "सिरदर्द"]):
        answer_hi = ("सिरदर्द के अलग-अलग कारण हो सकते हैं। आराम करें और पानी पिएँ। "
                     "यदि दर्द अचानक बहुत तेज हो, बार-बार हो या अन्य गंभीर लक्षण हों "
                     "तो तुरंत चिकित्सा सहायता लें।")
        answer_en = ("Headaches have different causes. Rest and drink water. "
                     "Seek urgent medical help for a sudden severe headache, repeated "
                     "episodes, or other serious symptoms.")
    else:
        answer_hi = ("मैं इस लक्षण के बारे में सीमित सामान्य जानकारी दे सकता/सकती हूँ। "
                     "कृपया बताएं: यह कब से है, कितना परेशान कर रहा है, और क्या कोई "
                     "अन्य लक्षण भी हैं? सही सलाह के लिए स्वास्थ्यकर्मी से बात करें।")
        answer_en = ("I can offer only limited general information. Please share how "
                     "long this has been happening, how severe it feels, and whether "
                     "there are other symptoms. For personal advice, contact a clinician.")
    answer = answer_en if q.language == "en" else answer_hi
    return {"answer": answer,
            "notice": "Demo only: not a diagnosis, prescription, or substitute for a clinician."}
EOF
