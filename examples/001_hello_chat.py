import os
from dotenv import load_dotenv
from glean.api_client import Glean, models
import json

load_dotenv()

def ask_glean(question: str) -> str:
    api_token = os.getenv("GLEAN_API_TOKEN")
    server_url = os.getenv("GLEAN_SERVER_URL")

    with Glean(api_token=api_token, server_url=server_url, timeout_ms=120000) as glean:
        
        response = glean.client.chat.create(
            messages = [
                {
                    "fragments": [
                        models.ChatMessageFragment(text=question)
                    ]
                }
            ],
            timeout_millis=120000
        )

    if response.messages:
        with open('resp.txt','w') as resp:
            resp.write(str(response.messages))
    
    
    return "No message received"


if __name__ == "__main__":
    answer = ask_glean("When is the next holiday in US?")
    print(answer)
