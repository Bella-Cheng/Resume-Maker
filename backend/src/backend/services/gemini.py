from google import genai

from backend.setting.setting import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

def test_gemini():
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents="請回答：Gemini API 連線成功"
    )

    return response.text

print(test_gemini())