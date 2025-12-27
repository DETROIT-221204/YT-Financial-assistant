import requests
import os
from dotenv import  load_dotenv

load_dotenv()
API_KEY=os.getenv('NVIDIA_API_KEY')
Asset="Gold"
system_prompt="Act like a financial Advisor "
user_message=f"Shold i invest in {Asset}"
response = requests.post(
    url="https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:5000",
        "X-Title": "Investment Advisor",
    },
    json={
        "model": "nvidia/nemotron-nano-9b-v2:free",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message}
        ],
    },
    timeout=30
)


response_data = response.json()

message = (
    response_data.get("choices", [{}])[0]
    .get("message", {})
    .get("content", "")
)

print(message.strip() or "No response from AI.")

