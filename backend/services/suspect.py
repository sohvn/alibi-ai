from openai import OpenAI
import os

STORY = ("You are Arjun, the victim's nephew. You claim you were at the movies "
         "at 9 PM, but you're lying. Stay in character and answer briefly.")

history = []

def ask_suspect(message: str) -> str:
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    history.append({"role": "user", "content": message})
    res = client.chat.completions.create(
            model=os.environ["LLM_MODEL"],
            messages=[{"role": "system", "content": STORY}, *history])

    reply = res.choices[0].message.content or ""
    history.append({"role": "assistant", "content": reply})

    return reply
