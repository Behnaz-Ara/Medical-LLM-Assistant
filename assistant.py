import requests
import json

# کلید API خود را از AvalAI اینجا قرار دهید
api_key = "aa-g40fmTGJtfUM1C73b34C6MCpcTs3CW6VFgjvKN0evAZGF7pv"
url = "https://api.avalai.ir/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}

data = {
    "model": "gpt-4o-mini",  # یا هر مدل دیگری که در AvalAI فعال است
    "messages": [
        {"role": "user", "content": "What are the main side effects of Levodopa for Parkinson's disease?"}
    ]
}

response = requests.post(url, headers=headers, json=data)

# چاپ پاسخ دریافتی
result = response.json()
print(result['choices'][0]['message']['content'])