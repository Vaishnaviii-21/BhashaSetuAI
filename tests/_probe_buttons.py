import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
os.environ["BHASHA_ENV"] = "development"
from streamlit.testing.v1 import AppTest

at = AppTest.from_file(
    os.path.join(os.path.dirname(__file__), "..", "app.py"),
    default_timeout=15,
)
at.session_state["language_chosen"] = False
at.run()
print("Exception:", at.exception)
print("Button count:", len(at.button))
for b in at.button:
    print(f"  key={b.key!r}  label={b.label!r}")
