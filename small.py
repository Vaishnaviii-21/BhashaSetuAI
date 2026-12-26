from pathlib import Path

ui = Path("components/ui.py")
text = ui.read_text(encoding="utf-8-sig")
extra = """[data-testid="stImage"] img { max-height:200px; width:auto !important;
    max-width:100% !important; display:block; margin:0 auto; }
[data-testid="stImage"], [data-testid="stImageContainer"] {
    width:100% !important; margin:0 auto; }
.hero { padding:12px 16px !important; }
.hero img { max-width:140px !important; }
.hero h1 { font-size:1.8rem !important; }
[data-testid="stMainBlockContainer"] { padding-top:2rem; }
</style>"""

if 'max-height:200px' in text:
    print("Already done")
elif "</style>" in text:
    ui.write_text(text.replace("</style>", extra, 1), encoding="utf-8")
    print("Smaller now")
else:
    print("Nothing changed")