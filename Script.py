import os
from google import genai
genai.configure(api_key=os.environ.get('GEMINI_API_KEY'))
model =genai.GenerativeModel('gemini-1.5-flash')
print(model.generate_content('Hello').text)
with open(’Script.sh'‚'r') as f:
code =f.read()
print(model.generate_content(code).text)
