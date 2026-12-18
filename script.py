import webbrowser
from pathlib import Path

html_file = Path(__file__).parent / "index.html"

if html_file.exists():
    webbrowser.open(html_file.as_uri())
    print(f"Opened {html_file}")
else:
    print("index.html not found. Put it in the same folder as script.py.")
