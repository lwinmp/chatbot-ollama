from ollama import chat

messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

print("Chat started (type 'exit' to quit)\n")

while True:
    user_input = input("You: ")
    if user_input.strip().lower() in {"exit", "quit"}:
        break

    messages.append({"role": "user", "content": user_input})

    print("Bot: ", end="", flush=True)
    full_reply = ""

    for chunk in chat(
        model="gemma4:12b",
        messages=messages,
        stream=True,
        think=False,
        options={"num_ctx": 32768}
    ):
        text = chunk.message.content
        print(text, end="", flush=True)
        full_reply += text

    print("\n")
    messages.append({"role": "assistant", "content": full_reply})