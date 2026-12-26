import json
from pathlib import Path

keys = ["login_continue", "login_google", "login_phone", "login_otp", "login_skip", "login_not_ready"]
english = ["Continue", "Sign in with Google", "Mobile number", "Send OTP",
           "Skip for now", "Sign-in is not ready yet. Please tap Skip for now."]
hindi = ["आगे बढ़ें", "Google से साइन इन करें", "मोबाइल नंबर", "OTP भेजें",
         "अभी छोड़ें", "साइन इन अभी तैयार नहीं है। कृपया 'अभी छोड़ें' दबाएँ।"]

for code in ["en", "hi", "bho", "awa", "braj"]:
    path = Path("locales") / f"{code}.json"
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    data.update(zip(keys, english if code == "en" else hindi))
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Updated", path)