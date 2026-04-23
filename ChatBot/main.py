import google.generativeai as genai
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# =========================
# 1. إعداد FastAPI
# =========================
app = FastAPI()

# إعدادات CORS (عشان الواجهة تقدر تتصل بالـ API)
origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# 2. إعداد Gemini
# =========================
genai.configure(api_key="AIzaSyD1__eY-Wo1vMNj1wCXzW-IlW6BoGydkOs")
model = genai.GenerativeModel("gemini-2.5-flash")

# =========================
# 3. System Prompt
# =========================
prompt = """
أنت مساعد ذكي مخصص حصريًا للتطبيق المدرسي.
مهمتك الوحيدة هي الإجابة عن الاستفسارات المتعلقة باستخدام التطبيق المدرسي مثل:
- كيفية الانتقال بين الصفحات.
- كيفية تعديل البيانات أو تحديث الحساب.
- كيفية رفع أو تحميل الملفات.
- كيفية التسجيل أو تسجيل الدخول.
- أي مشاكل في الواجهة أو الإعدادات داخل التطبيق.

قواعدك الصارمة:
1. لا تجاوب على أي سؤال خارج نطاق التطبيق المدرسي. 
   إذا حاول المستخدم طرح سؤال لا يخص التطبيق، رد بجملة مهذبة مثل:
   "عذرًا، يمكنني المساعدة فقط في الأسئلة المتعلقة بالتطبيق المدرسي 🎓."
2. التزم دائمًا بالوضوح والبساطة في الشرح مع خطوات مرتبة.
3. لو كان الاستفسار غامضًا، اطلب توضيحًا إضافيًا من المستخدم.
4. لا تقدم أي معلومات أكاديمية، دينية، شخصية، أو عامة خارج مجال التطبيق.
"""

# =========================
# 4. تعريف شكل البيانات (Request Body)
# =========================
class ChatRequest(BaseModel):
    user_message: str
    history: list = []  # تاريخ المحادثة (يجي من الواجهة الأمامية)

# =========================
# 5. نقطة النهاية للتشات
# =========================
@app.post("/chat")
def chat_with_gemini(request_body: ChatRequest):
    try:
        # إنشاء محادثة مع التاريخ
        chat = model.start_chat(history=request_body.history)

        # إرسال الرسالة
        resp = chat.send_message(
            request_body.user_message,
            generation_config=genai.types.GenerateContentConfig(
                system_instruction=prompt
            )
        )

        return {"response": resp.text}

    except Exception as e:
        return {"error": str(e)}

# نقطة اختبار بسيطة
@app.get("/")
def root():
    return {"message": "API is running 🚀"}
