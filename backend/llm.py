import google.generativeai as genai

# 🔑 put your API key here
genai.configure(api_key="AIzaSyCqQNigpAn6uyAgJPaLJPK31PN4Tz85XYA")

model = genai.GenerativeModel("gemini-2.5-flash")

def llm(prompt: str):
    response = model.generate_content(prompt)
    return response.text