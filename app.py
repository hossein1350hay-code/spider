
import streamlit as st

st.set_page_config(
    page_title="SPIDER PANEL",
    page_icon="🕷️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #090b12;
    color: white;
}
h1, h2, h3 {
    color: #a855f7;
}
[data-testid="stMetric"] {
    background: #171827;
    padding: 20px;
    border-radius: 15px;
}
</style>
""", unsafe_allow_html=True)

st.title("🕷️ SPIDER TELEGRAM PANEL")
st.caption("Telegram Channel Analytics Dashboard")

channel = st.text_input(
    "آیدی کانال عمومی",
    value="@thehoseink"
)

st.divider()

st.subheader("📊 مدیریت کانال")

col1, col2 = st.columns(2)

with col1:
    st.metric("کانال انتخاب‌شده", channel)

with col2:
    st.metric("وضعیت اتصال", "در انتظار اتصال")

st.info("برای دریافت آمار، ابتدا اتصال تلگرام باید راه‌اندازی شود.")

st.subheader("🔍 بررسی پست")
post_link = st.text_input(
    "لینک پست کانال",
    placeholder="https://t.me/channel/123"
)

if st.button("بررسی پست"):
    if post_link.startswith("https://t.me/"):
        st.success("لینک معتبر است؛ مرحله دریافت آمار در نسخه بعدی فعال می‌شود.")
    else:
        st.error("لطفاً لینک معتبر تلگرام وارد کن.")

st.divider()
st.caption("SPIDER PANEL | Personal Dashboard")
