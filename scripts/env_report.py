"""สร้างไฟล์ env_report.txt บันทึกสภาพแวดล้อมที่ใช้รัน (commit ไฟล์นี้ส่งให้ grader)

รัน:  python scripts/env_report.py   (ต้อง activate venv ก่อน)
ไม่บันทึกค่า API_KEY ลงไฟล์ บอกเพียงว่าตั้งค่าแล้วหรือยัง
"""
import platform
import sys
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from app import config  # noqa: E402


def version_of(package):
    try:
        return metadata.version(package)
    except metadata.PackageNotFoundError:
        return "not installed"


in_venv = sys.prefix != sys.base_prefix
lines = [
    f"python={platform.python_version()}",
    f"os={platform.system()}",
    f"in_venv={'yes' if in_venv else 'no'}",
    f"venv_dir={Path(sys.prefix).name if in_venv else '-'}",
    f"python-dotenv={version_of('python-dotenv')}",
    f"pytest={version_of('pytest')}",
    f"student_id={config.STUDENT_ID or '-'}",
    f"api_key_set={'yes' if config.API_KEY else 'no'}",
]
(ROOT / "env_report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
print("wrote env_report.txt")
