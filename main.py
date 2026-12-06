"""รัน textkit กับข้อความตัวอย่าง:  python main.py"""
from app import config
from app.textkit import capitalize_words, clean_text, count_words, reverse_words, shorten

SAMPLE = "  hello   FIRST year  students of data science  "

print(f"{config.APP_NAME} for student {config.STUDENT_ID or '(STUDENT_ID not set)'}")
print("api key:", "set" if config.API_KEY else "NOT SET")   # ห้ามพิมพ์ค่า key จริงออกหน้าจอ
print("count_words:", count_words(SAMPLE))
print("reverse_words:", reverse_words(clean_text(SAMPLE)))
print("clean_text:", clean_text(SAMPLE))
print("capitalize_words:", capitalize_words(clean_text(SAMPLE)))
print(f"shorten({config.MAX_WORDS}):", shorten(clean_text(SAMPLE), config.MAX_WORDS))
