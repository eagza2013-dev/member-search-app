import streamlit as st
import pandas as pd

# 1. ตั้งค่าหน้าเว็บ
st.set_page_config(page_title="ระบบค้นหาข้อมูลสมาชิก", page_icon="🔍")


# 2. ฟังก์ชันดึงข้อมูลจาก Google Sheets (ออนไลน์)
@st.cache_data(ttl=60)
def load_data_from_google():
    # ตรวจสอบลิงก์ให้แน่ใจว่าลงท้ายด้วย /export?format=csv
    sheet_url = "https://docs.google.com/spreadsheets/d/1pS9lWUA7JJlpohEKFDCtCKYVUKjNZeWgjnHDW5Z0qDM/export?format=csv"

    try:
        # 1. อ่านไฟล์ CSV
        df = pd.read_csv(sheet_url, dtype=str)  # อ่านทุกอย่างเป็นข้อความป้องกันรหัสเพี้ยน

        # 2. ล้างช่องว่างที่ "ชื่อคอลัมน์" (ป้องกัน ' ID ' หรือ 'Name ')
        df.columns = df.columns.str.strip()

        # 3. สร้าง Dictionary โดยบังคับให้ทั้ง Key และ Value ไม่มีช่องว่าง
        # และทำให้ ID เป็นตัวพิมพ์ใหญ่ทั้งหมดเพื่อเช็คง่ายๆ
        clean_data = {}
        for index, row in df.iterrows():
            # ใช้ชื่อคอลัมน์ตามที่ปรากฏในภาพของคุณ (ID และ Name)
            key = str(row['ID']).strip().upper()
            value = str(row['Name']).strip()
            clean_data[key] = value

        return clean_data
    except Exception as e:
        st.error(f"⚠️ เกิดข้อผิดพลาด: {e}")
        return {}


# 3. ส่วนแสดงผลบนหน้าเว็บ
st.title("🔍 ระบบค้นหาข้อมูลสมาชิก (Online)")
st.write("กรอกชุดรหัสเพื่อตรวจสอบรายชื่อในฐานข้อมูลกลาง")

search_id = st.text_input("กรอกชุดเลขที่ต้องการค้นหา:", placeholder="เช่น A25691").strip().upper()

if st.button("ค้นหาข้อมูล"):
    database = load_data_from_google()

    if search_id in database:
        st.success(f"✅ พบข้อมูล!")
        st.subheader(f"รหัส: {search_id}")
        st.subheader(f"ชื่อเจ้าของ: {database[search_id]}")
    elif search_id == "":
        st.warning("กรุณากรอกรหัสก่อนกดค้นหา")
    else:
        st.error("❌ ไม่พบข้อมูลในระบบ")