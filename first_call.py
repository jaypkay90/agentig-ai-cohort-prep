from dotenv import load_dotenv
import anthropic
import os

load_dotenv()
client = anthropic.Anthropic(
    api_key=os.environ.get("ANTHROPIC_API_KEY"),
)

response = client.messages.create(
    model=os.environ.get("ANTHROPIC_MODEL"),
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": "Name 5 animals"
        }
    ]
)
print("response.content -->", response.content)

for block in response.content:
    if block.type == "text":
        print(block.text)


