"""`python run.py observe` 를 실행해 통합 표·분리 표 결과를 PNG 로 저장한다.

사용법: python scripts/capture_observe.py  (playwright, Microsoft Edge 필요)
그림은 실행 출력 글자를 그대로 그린 것이며, 출력 내용은 고치지 않는다.
"""
import html
import os
import subprocess
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "presentation"

output = subprocess.run(
    [sys.executable, "run.py", "observe"], cwd=ROOT, check=True, capture_output=True,
    text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1"),
).stdout

flat = output[: output.index("### 3.")].strip()
split = output[output.index("### 3.") : output.index("### 4.")].strip()

with sync_playwright() as p:
    browser = p.chromium.launch(channel="msedge")
    page = browser.new_page(device_scale_factor=2)
    for name, text in (("flat-capture.png", flat), ("split-capture.png", split)):
        page.set_content(
            "<body style='margin:0;background:#1e1e1e'><pre style='display:inline-block;margin:0;padding:20px;"
            "color:#eee;font:15px/1.6 Consolas,\"Malgun Gothic\",monospace'>"
            f"$ python run.py observe\n\n{html.escape(text)}</pre></body>"
        )
        page.locator("pre").screenshot(path=OUT / name)
        print("저장:", (OUT / name).relative_to(ROOT))
    browser.close()

print()
print(flat)
print()
print(split)
