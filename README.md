# textkit (Lab 4)

เครื่องมือจัดการข้อความ ต่อยอดจาก Lab 3 ใน Lab นี้โค้ดเขียนเสร็จแล้ว งานของคุณคือ **ตั้งค่าสภาพแวดล้อม** ให้ใครก็ติดตั้งและรันได้
และ **ย้ายค่าตั้งค่าและความลับออกจากโค้ด** ไปไว้ในไฟล์ `.env`

## การติดตั้ง

1.สร้าง Virtual Environment และเปิดใช้งาน:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1

## การตั้งค่า
APP_NAME=textkit

API_KEY=<ใส่รหัส API Key ของคุณ>

MAX_WORDS=5

STUDENT_ID=<รหัสนักศึกษา 11 หลัก>

## การรัน

```
python main.py
pytest -v
```

## ผู้จัดทำ

นาย วรเมธ ดวงจันทร์ 69114540402
