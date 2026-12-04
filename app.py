import streamlit as st

st.set_page_config(
    page_title="SPIDER VIEW PANEL",
    page_icon="🕷️",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: #080812;
    color: white;
}
h1, h2, h3 {
    color: #b66cff !important;
}
.stButton button {
    background: #852cff;
    color: white;
    border-radius: 12px;
    width: 100%;
    border: none;
    height: 45px;
}
</style>
""", unsafe_allow_html=True)

st.title("🕷️ SPIDER VIEW PANEL")
st.caption("PERSONAL TELEGRAM MANAGEMENT")

st.divider()

st.subheader("📢 ثبت سفارش بازدید")

channel = st.text_input(
    "آیدی کانال",
    "@thehoseink"
)

link = st.text_input(
    "لینک پست تلگرام",
    placeholder="https://t.me/channel/123"
)

count = st.selectbox(
    "تعداد بازدید درخواستی",
    [100, 500, 1000, 2000, 5000]
)

if st.button("ثبت درخواست"):
    if link.startswith("https://t.me/"):
        st.success("درخواست ثبت شد.")
        st.write("لینک:", link)
        st.write("تعداد درخواستی:", count)
        st.info("در انتظار اجرای دستی و مجاز")
    else:
        st.error("لینک معتبر تلگرام وارد کن.")

st.divider()
st.subheader("📊 مدیریت")

col1, col2 = st.columns(2)

with col1:
    st.metric("سفارش‌ها", "0")

with col2:
    st.metric("وضعیت", "آماده")

st.caption("SPIDER VIEW PANEL © 2026")