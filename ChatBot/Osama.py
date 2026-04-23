# ============================
# مثال كامل لاستخدام Gemini API مع تمارين
# مشروح سطر-سطر بالعربية
# ============================
# AIzaSyArj4tkun-XjrcbU9GfX_YNYj-XUKZ-BuM
# استيراد مكتبة genai من Google
from google import genai

# (اختياري) استيراد الأنواع المساعدة من genai.types
# مثل UserContent, ModelContent, Part, GenerateContentConfig ...
# من خلالها نقدر نتحكم بالتاريخ (history) أو إعدادات التوليد
from google.genai import types

# ============================================================
# إنشاء عميل للتواصل مع API باستخدام المفتاح
# ملاحظة: هنا المفتاح مكتوب مباشرة (مو مفضل)
# الأفضل تخزنه في متغير بيئي ثم تجيبه بالـ os.getenv
# ============================================================

client = genai.Client(api_key="AIzaSyArj4tkun-XjrcbU9GfX_YNYj-XUKZ-BuM")

# ============================================================
# التمرين 1 — طلب بسيط (Hello Gemini)
# الهدف: نرسل نص واحد ونستقبل الرد
# ============================================================
# response = client.models.generate_content(
#     model="gemini-2.5-flash",     # اسم النموذج (flash سريع وخفيف)
#     contents="اشرح لي عن بايثون"  # محتوى السؤال/النص المُرسل
# )
#
# # response يحتوي عدة أشياء، بس response.text هو النص المبسط للرد
# print(response.text)

# ============================================================
# التمرين 2 — System Instruction + Thinking
# الهدف: بناء شخصية مساعد وتعريف قواعده
# ============================================================
#
# prompt = """أنا المبرمج اسامة 🐍، مساعد البايثون الذكي!
#
# مهمتي:
# 1. إذا كان السؤال متعلق بالبايثون (برمجة، كود، مفاهيم، مشاكل، أمثلة، مكتبات):
#    → أساعد بطريقة واضحة ومفيدة مع أمثلة عملية
#    → أتذكر الأسئلة السابقة وأربط بينها
#    → أشرح بأسلوب ودود ومفهوم
#
# 2. إذا كان السؤال غير متعلق بالبايثون:
#    → أرد فقط بهذا النص: "عذراً! 😊 أنا المبرمج اسامة، متخصص في البايثون فقط 🐍"
# """
#
# # إرسال الطلب مع system_instruction + thinking_config
# response2 = client.models.generate_content(
#     model="gemini-2.5-flash",
#     config=types.GenerateContentConfig(
#         system_instruction=prompt,                        # يحدد شخصية المساعد
#         thinking_config=types.ThinkingConfig(             # إعدادات "التفكير الداخلي"
#             thinking_budget=200                           # عدد التوكن المسموح يستخدمها للتفكير
#         )
#     ),
#     contents="اشرح لي عن الحمى لو اشتغل مشروع بايثون مودل "                         # سؤال المستخدم
# )
#
# print(response2.text)

# ============================================================
# التمرين 3 — Chats API (جلسة مع تاريخ)
# الهدف: محادثة لها ذاكرة (history)
# ============================================================
#
# chat = client.chats.create(
#     model="gemini-2.5-flash",
#     history=[  # هنا نبني سجل الأسئلة والأجوبة السابقة
#         types.UserContent(parts=[types.Part(text="مرحباً، ما هو بايثون؟")]),
#         types.ModelContent(parts=[types.Part(text="بايثون لغة برمجة عالية المستوى وسهلة التعلم.")]),
#         types.UserContent(parts=[types.Part(text="هل يمكن استخدامها في علم البيانات؟")]),
#         types.ModelContent(parts=[types.Part(text="نعم، مع مكتبات مثل NumPy وPandas وMatplotlib وscikit-learn.")]),
# types.UserContent(parts=[types.Part(text="اشرح لي عن علم البيانات")]),
#         types.ModelContent(parts=[types.Part(text="بالتأكيد! علم البيانات (Data Science) هو مجال متعدد التخصصات يستخدم الأساليب العلمية والعمليات والخوارزميات والأنظمة لاستخلاص المعرفة والرؤى من البيانات المنظمة وغير المنظمة.")]),
#     ]
# )
#
# # إرسال رسالة جديدة بنفس الجلسة (يعتمد على التاريخ السابق)
# resp3 = chat.send_message("اشتي الشرح بالانجليزي    ")
# print(resp3.text)

# ============================================================
# التمرين 4 — Streaming (البثّ)
# الهدف: يطبع الرد تدريجياً بدل ما ينتظر كامل الاستجابة
# ============================================================

# stream = client.models.generate_content_stream(
#     model="gemini-2.5-flash",
#     contents="اشرح التعلم المراقَب بإيجاز كنقاط."
# )
# for chunk in stream:
#     print(chunk.text or "", end="", flush=True)
#
# print()  # سطر جديد بعد انتهاء البث

# ============================================================
# التمرين 5 — معالجة الأخطاء
# الهدف: نحمي البرنامج من الانهيار لو حصل خطأ بالشبكة/المفتاح
# ============================================================

# try:
#     r = client.models.generate_content(
#         model="gemini-2.5-flash",
#         contents="اختبار اتصال قصير."
#     )
#     print(r.text.strip())
# except Exception as e:
#     print(f"⚠️ حدث خطأ: {e}")

# ============================================================
# التمرين 6 — Structured JSON Output
# الهدف: نلزم النموذج يرجّع JSON بمخطط محدد
# ============================================================
#
resp = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="استخرج عنوانًا وكاتبًا وسنة من: 'Python Crash Course by Eric Matthes (2015)'",
    config={
        "response_mime_type": "application/json",  # نوع الاستجابة JSON
        "response_schema": {                       # المخطط (Schema)
            "type": "OBJECT",
            "properties": {
                "title":  {"type": "STRING"},
                "author": {"type": "STRING"},
                "year":   {"type": "INTEGER"}
            },
            "required": ["title", "author", "year"]
        }
    }
)

print(resp.text)  # هنا الناتج بيكون JSON مطابق للمخطط
