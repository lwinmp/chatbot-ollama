from ollama import chat

response = chat(
    model="gemma4:12b",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hi! Can you help me with a task?"}
    ],
    think=False,  # Set to True for complex reasoning
    options={"num_ctx": 32768}  # Increases memory from the 4096 default
)

print(response.message.content)