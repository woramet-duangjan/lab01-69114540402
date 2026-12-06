"""test ของฟังก์ชันใน app/textkit.py — ผ่านตั้งแต่แรก ไม่ต้องแก้"""
from app.textkit import capitalize_words, clean_text, count_words, reverse_words, shorten


def test_count_words():
    assert count_words("hello first year") == 3


def test_count_words_empty():
    assert count_words("") == 0


def test_reverse_words():
    assert reverse_words("hello first year") == "year first hello"


def test_clean_text():
    assert clean_text("  Hello   WORLD ") == "hello world"


def test_capitalize_words():
    assert capitalize_words("hello first year") == "Hello First Year"


def test_shorten_cuts_long_text():
    assert shorten("a b c d e f g", 3) == "a b c ..."


def test_shorten_keeps_short_text():
    assert shorten("a b", 3) == "a b"
