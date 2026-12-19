import sys
import urllib.request

try:
    urllib.request.urlopen(
        "http://127.0.0.1:8501/_stcore/health",
        timeout=5
    )
except Exception:
    sys.exit(1)

sys.exit(0)
