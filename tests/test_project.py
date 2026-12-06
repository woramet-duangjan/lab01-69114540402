"""test ของไฟล์ประกอบโปรเจกต์: .gitignore, .env.example และ requirements.txt"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEMO_KEY = "tk-demo-7f3a9c2e51b84d06"
NAMES = ["APP_NAME", "API_KEY", "MAX_WORDS", "STUDENT_ID"]


def read_lines(name):
    path = ROOT / name
    assert path.exists(), f"{name} not found in the project folder"
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.strip().startswith("#")]


def test_gitignore_ignores_env_and_venv():
    lines = read_lines(".gitignore")
    assert ".env" in lines, "add a line .env to .gitignore"
    assert ".venv/" in lines or ".venv" in lines, "add a line .venv/ to .gitignore"


def test_env_example_has_all_names_and_no_secret():
    lines = read_lines(".env.example")
    values = dict(line.split("=", 1) for line in lines if "=" in line)
    missing = [n for n in NAMES if n not in values]
    assert not missing, f".env.example is missing: {', '.join(missing)}"
    assert DEMO_KEY not in values["API_KEY"], ".env.example must not contain the real API key"


def test_requirements_are_pinned():
    lines = read_lines("requirements.txt")
    assert any(line.lower().startswith("python-dotenv==") for line in lines), \
        "add python-dotenv==<version> to requirements.txt"
    loose = [line for line in lines if "==" not in line]
    assert not loose, f"pin every package with ==, not pinned: {', '.join(loose)}"
