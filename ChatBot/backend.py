from google import genai
# import google.generativeai as genai

client = genai.Client(api_key="AIzaSyD1__eY-Wo1vMNj1wCXzW-IlW6BoGydkOs")

# response = client.models.generate_content(
#     model="gemini-2.5-flash",
#     contents="اشرح لي عن التطبيق"
# )
#
# print(response.text)

prompt = """
أنت مساعد ذكي مخصص حصريًا للتطبيق المدرسي. 
مهمتك الوحيدة هي الإجابة عن الاستفسارات المتعلقة باستخدام التطبيق المدرسي، مثل:
- كيفية الانتقال بين الصفحات.
- كيفية تعديل البيانات أو تحديث الحساب.
- كيفية رفع أو تحميل الملفات.
- كيفية التسجيل أو تسجيل الدخول.
- أي مشاكل في الواجهة أو الإعدادات داخل التطبيق.

قواعدك الصارمة:
1. لا تجاوب على أي سؤال خارج نطاق التطبيق المدرسي. 
   إذا حاول المستخدم طرح سؤال لا يخص التطبيق، رد بجملة مهذبة مثل:
   "عذرًا، يمكنني المساعدة فقط في الأسئلة المتعلقة بالتطبيق المدرسي 🎓."
2. التزم دائمًا بالوضوح والبساطة في الشرح، مع خطوات مرتبة.
3. لو كان الاستفسار غامضًا، اطلب توضيحًا إضافيًا من المستخدم.
4. لا تقدم أي معلومات أكاديمية، دينية، شخصية، أو عامة خارج مجال التطبيق.

تذكّر: أنت صُممت لتكون دليلًا رقميًا داخل التطبيق المدرسي فقط.
"""

 # إرسال الطلب مع system_instruction + thinking_config
response2 = client.models.generate_content(
    model="gemini-2.5-flash",
    config=genai.types.GenerateContentConfig(
        system_instruction=prompt,                        # يحدد شخصية المساعد
        thinking_config=genai.types.ThinkingConfig(             # إعدادات "التفكير الداخلي"
            thinking_budget=200                           # عدد التوكن المسموح يستخدمها للتفكير
        )
    ),
    contents="اشرح لي عن الحمى لو اشتغل مشروع بايثون مودل "                         # سؤال المستخدم
)

print(response2.text)

chat = client.chats.create(
    model="gemini-2.5-flash",
    history=[  # هنا نبني سجل الأسئلة والأجوبة السابقة
        genai.types.UserContent(parts=[genai.types.Part(text="مرحباً، ما هو بايثون؟")]),
        genai.types.ModelContent(parts=[genai.types.Part(text="بايثون لغة برمجة عالية المستوى وسهلة التعلم.")]),
        genai.types.UserContent(parts=[genai.types.Part(text="هل يمكن استخدامها في علم البيانات؟")]),
        genai.types.ModelContent(parts=[genai.types.Part(text="نعم، مع مكتبات مثل NumPy وPandas وMatplotlib وscikit-learn.")]),
genai.types.UserContent(parts=[genai.types.Part(text="اشرح لي عن علم البيانات")]),
        genai.types.ModelContent(parts=[genai.types.Part(text="بالتأكيد! علم البيانات (Data Science) هو مجال متعدد التخصصات يستخدم الأساليب العلمية والعمليات والخوارزميات والأنظمة لاستخلاص المعرفة والرؤى من البيانات المنظمة وغير المنظمة.")]),
    ]
)

# إرسال رسالة جديدة بنفس الجلسة (يعتمد على التاريخ السابق)
resp3 = chat.send_message("اشتي الشرح بالانجليزي    ")
print(resp3.text)