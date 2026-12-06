"""ฟังก์ชันจัดการข้อความของ textkit (ต่อยอดจาก Lab 3) — ไฟล์นี้เขียนเสร็จแล้ว ไม่ต้องแก้ใน Lab 4"""


def count_words(text):
    """นับจำนวนคำ (คั่นด้วยช่องว่าง)"""
    return len(text.split())


def reverse_words(text):
    """กลับลำดับคำ"""
    return " ".join(reversed(text.split()))


def clean_text(text):
    """ตัดช่องว่างหัวท้าย ยุบช่องว่างซ้อน และทำเป็นตัวพิมพ์เล็ก"""
    return " ".join(text.split()).lower()


def capitalize_words(text):
    """ขึ้นต้นทุกคำด้วยตัวพิมพ์ใหญ่"""
    return " ".join(w.capitalize() for w in text.split())


def shorten(text, max_words):
    """ตัดข้อความให้เหลือไม่เกิน max_words คำ ถ้าถูกตัดให้ต่อท้ายด้วย ..."""
    words = text.split()
    if len(words) <= max_words:
        return " ".join(words)
    return " ".join(words[:max_words]) + " ..."
