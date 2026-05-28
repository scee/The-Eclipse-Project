import ollama

with open("prompts/system_prompt.txt", "r") as file:
    system_prompt = file.read()
    

def ask_model(user_input: str) -> str:
    response = ollama.chat(
        model="mistral",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_input}
        ]
    )

    return response["message"]["content"]