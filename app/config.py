"""ค่าตั้งค่าของ textkit (Lab 4)

ตอนนี้ค่าทั้งหมดถูกเขียนตรงในโค้ด (hard-code) ซึ่งไม่ปลอดภัย:
API_KEY เป็นความลับ ถ้า push ขึ้น GitHub ใครก็เห็น
งานของคุณใน Lab 4 คือย้ายค่าเหล่านี้ไปไว้ในไฟล์ .env แล้วให้ไฟล์นี้อ่านค่าด้วย load_dotenv() และ os.getenv()
"""

APP_NAME = "textkit"
API_KEY = "tk-demo-7f3a9c2e51b84d06"
MAX_WORDS = 5
STUDENT_ID = ""
