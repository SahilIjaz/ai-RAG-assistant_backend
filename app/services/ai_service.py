import anthropic
from app.config.settings import ANTHROPIC_API_KEY

client = anthropic.Anthropic(
    api_key=ANTHROPIC_API_KEY
)


def ask_claude(question: str):

    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=300,
        messages=[
            {"role": "user", "content": question}
        ]
    )

    return response.content[0].text