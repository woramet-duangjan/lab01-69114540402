"""test ของ app/config.py — จะผ่านเมื่อ config.py อ่านค่าจาก environment variable (ผ่าน .env) แล้ว

monkeypatch.setenv() ตั้ง environment variable ชั่วคราวเฉพาะใน test นั้น แล้ว importlib.reload() โหลด config.py ใหม่
ให้อ่านค่าอีกครั้ง (เหมือนเริ่มโปรแกรมใหม่) ข้อความหลัง assert คือคำใบ้เมื่อ test ไม่ผ่าน
"""
import importlib
import re
from pathlib import Path

import app.config as config

DEMO_KEY = "tk-demo-7f3a9c2e51b84d06"


def load_config(monkeypatch, **env):
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    return importlib.reload(config)


def test_api_key_comes_from_env(monkeypatch):
    c = load_config(monkeypatch, API_KEY="key-from-test")
    assert c.API_KEY == "key-from-test", "config.py must read API_KEY with os.getenv()"


def test_max_words_comes_from_env_as_int(monkeypatch):
    c = load_config(monkeypatch, MAX_WORDS="7")
    assert c.MAX_WORDS == 7, "config.py must read MAX_WORDS with os.getenv() and convert it with int()"


def test_no_secret_in_source():
    source = Path(config.__file__).read_text(encoding="utf-8")
    assert DEMO_KEY not in source, "remove the hard-coded API key from app/config.py (move it to .env)"
    assert not re.search(r"""API_KEY\s*=\s*["'][^"']+["']""", source), "API_KEY must not be a string literal in the code"


def test_student_id_is_set():
    c = importlib.reload(config)
    assert re.fullmatch(r"\d{11}", c.STUDENT_ID), "put STUDENT_ID=<your 11-digit student id> in .env"
