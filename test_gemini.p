import os, time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv(encoding="utf-8-sig")
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"),
                      http_options=types.HttpOptions(timeout=30000))

for model in ["gemini-3.8-flash", "gemini-3.5-flash-lite"]:
    start = time.time()
    try:
        reply = client.models.generate_content(model=model, contents="Say hello")
        print(model, "OK:", reply.text)
    except Exception as error:
        print(model, "FAILED:", error)
    print("Seconds:", round(time.time() - start))