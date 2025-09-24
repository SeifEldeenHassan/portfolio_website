# عرض نصوص
# st.title("العنوان الكبير")
# st.header("عنوان فرعي")
# st.subheader("عنوان أصغر")
# st.text("نص عادي")
# st.write("بيكتب أي حاجة: نص، رقم، DataFrame ...")
# st.markdown("### ممكن تكتب Markdown هنا")
#-------------------------------------------------------------------
# عرض البيانات والجداول
# st.dataframe(df)        # جدول قابل للفرز والبحث
# st.table(df.head())     # جدول ثابت
# st.json({"name": "Seif", "age": 22})
# st.metric("Temperature", "70 °F", "1.2 °F")  # قيمة + فرق
#----------------------------------------------------------------
# رسومات ووسائط
# st.image("photo.png", caption="صورة", use_column_width=True)
# st.audio("song.mp3")
# st.video("video.mp4")
#-------------------------------------------------------
#عناصر إدخال المستخدم (Widgets)
# name = st.text_input("اكتب اسمك:")
# age = st.number_input("ادخل عمرك:", min_value=0, max_value=100)
# option = st.selectbox("اختر لغة:", ["Python", "C++", "Java"])
# choices = st.multiselect("اختر هواياتك:", ["Football", "Coding", "Reading"])
# agree = st.checkbox("موافق")
# btn = st.button("اضغطني")
# slider_val = st.slider("اختار رقم:", 0, 100, 25)
#-------------------------------------------------------
# الرسوم البيانية
# import matplotlib.pyplot as plt
# import numpy as np
#
# # Line chart
# st.line_chart(df)
#
# # Bar chart
# st.bar_chart(df)
#
# # Matplotlib
# fig, ax = plt.subplots()
# ax.plot(np.random.randn(50))
# st.pyplot(fig)
#-------------------------------------------------------
# تحميل ورفع ملفات
# file = st.file_uploader("ارفع ملف CSV")
# if file is not None:
#     df = pd.read_csv(file)
#     st.dataframe(df)
#--------------------------------------------------------
# متقدم (تفاعل + تنظيم)
# with st.sidebar:
#     st.header("القائمة الجانبية")
#     st.radio("اختر صفحة:", ["الرئيسية", "حول"])
#
# st.progress(50)  # شريط تقدم
# st.spinner("جاري التحميل...")  # يظهر رسالة انتظار مؤقتًا
# st.success("تم بنجاح ✅")
# st.error("في خطأ ❌")
# st.warning("تحذير ⚠️")
# st.info("معلومة ℹ️")
# # ----------------------------------------------------------------------------------------------------
# import streamlit as st
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
#
# # ===================== 🟢 Login Page =====================
# st.title("🔐 Login Page")
#
# # تخزين بيانات المستخدمين (ممكن تخليها من DB في المستقبل)
# users = {
#     "seif": "1234",
#     "admin": "admin123",
# }
#
# # إدخال Username + Password
# username = st.text_input("👤 Username")
# password = st.text_input("🔑 Password", type="password")
#
# # زر تسجيل الدخول
# login_btn = st.button("Login")
#
# # حالة تسجيل الدخول
# if "logged_in" not in st.session_state:
#     st.session_state.logged_in = False
#
# if login_btn:
#     if username in users and users[username] == password:
#         st.session_state.logged_in = True
#         st.success(f"✅ Welcome {username}!")
#     else:
#         st.error("❌ Invalid username or password")
#
# # ===================== 🟢 بعد تسجيل الدخول =====================
# if st.session_state.logged_in:
#
#     st.title("🚀 Mini Streamlit Demo")
#     st.header("مرحبا بيك في تجربتك الأولى مع Streamlit")
#     st.subheader("دي صفحة تجريبية")
#
#     st.text("Streamlit بيخليك تعمل Web Apps بالبايثون بسهولة جدا.")
#
#     # 📊 جدول بسيط
#     data = {
#         "Name": ["Seif", "Ali", "Omar"],
#         "Age": [22, 25, 30],
#         "Score": [90, 80, 95]
#     }
#     df = pd.DataFrame(data)
#     st.dataframe(df)
#
#     # 🎛️ Widgets
#     name = st.text_input("اكتب اسمك:")
#     age = st.slider("اختر عمرك:", 0, 100, 20)
#     hobby = st.selectbox("اختر هوايتك:", ["Football", "Coding", "Reading"])
#
#     if st.button("Submit"):
#         st.success(f"أهلا {name}! عمرك {age}، وهوايتك {hobby} 🎉")
#
#     # 📈 رسمة Matplotlib
#     st.header("رسم بياني تجريبي")
#     arr = np.random.randn(50).cumsum()
#     fig, ax = plt.subplots()
#     ax.plot(arr)
#     st.pyplot(fig)
#
#     # 📂 رفع ملفات
#     uploaded_file = st.file_uploader("ارفع ملف CSV")
#     if uploaded_file is not None:
#         df2 = pd.read_csv(uploaded_file)
#         st.write("محتويات الملف:")
#         st.dataframe(df2)
#
#     # 🧭 Sidebar
#     with st.sidebar:
#         st.header("القائمة الجانبية")
#         st.info("ممكن تحط هنا إعدادات أو تنقل بين صفحات")
