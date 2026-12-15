from config import SYSTEM_PROMPT, OLLAMA_MODEL
from providers import ask_ollama

messages = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

print("=" * 40)
print("       SIMPLE QWEN3 CHATBOT")
print("=" * 40)
print(f"Model: {OLLAMA_MODEL}")
print("Type 'exit' to quit.")

while True:

    user_input = input("\nYou: ")

    if user_input.lower() in ["exit", "quit", "stop"]:
        print("Chatbot closed.")
        break

    if not user_input.strip():
        continue

    messages.append({
        "role": "user",
        "content": user_input
    })

    answer = ask_ollama(messages)

    if answer:
        messages.append({
            "role": "assistant",
            "content": answer
        })
    else:
        messages.pop()
