from pathlib import Path

page = Path("pages/welcome.py")
text = page.read_text(encoding="utf-8-sig")
new = ('st.image("assets/logo.png", use_container_width=True)\n'
       '    st.subheader(t("welcome_subheading"))')

for old in ['hero(t("app_name"), t("welcome_subheading"))',
            'st.title(t("app_name"))\n    st.write(t("welcome_subheading"))']:
    if old in text:
        page.write_text(text.replace(old, new), encoding="utf-8")
        print("Logo added")
        break
else:
    print("Nothing changed")