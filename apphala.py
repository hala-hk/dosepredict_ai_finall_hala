import streamlit as st
from dose_model import predict_dose

st.set_page_config(
    page_title="💊 DosePredict AI",
    layout="centered"
)

st.markdown("## 🧬 BIOSYNC")
st.markdown("### 🤖 DosePredict AI")
st.write("💡 نظام ذكي لتحديد الجرعات الدوائية بشكل شخصي")

st.markdown("---")

name = st.text_input("👤 الاسم الكامل")
age = st.number_input("🎂 العمر", min_value=1, max_value=100)
weight = st.number_input("⚖️ الوزن (كغ)", min_value=10, max_value=200)

st.markdown("### 🏥 الحالة الصحية")
kidney = st.checkbox("🫁 يعاني من مرض في الكلى")
liver = st.checkbox("🧠 يعاني من مرض في الكبد")

st.markdown("---")

if st.button("🧮 احسب الجرعة"):
    if not name:
        st.warning("⚠️ الرجاء إدخال الاسم")
    else:
        dose = predict_dose(age, weight)

        risk = "🟢 منخفض"
        if kidney or liver:
            risk = "🔴 مرتفع"

        st.success(f"👤 الاسم: {name}")
        st.success(f"💊 الجرعة المقترحة: {round(dose)} mg")
        st.info(f"⚠️ مستوى الخطر: {risk}")
