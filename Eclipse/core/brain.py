import ollama
from core.memory import load_memory, save_memory, should_save_message
from core.logger import log_message
from core.long_term_memory import format_long_term_memory


with open("prompts/system_prompt.txt", "r", encoding="utf-8") as file:
    system_prompt = file.read()

long_term_context = format_long_term_memory()

if long_term_context:
    system_prompt = system_prompt + "\n\n" + long_term_context

messages = [
    {"role": "system", "content": system_prompt}
]

messages.extend(load_memory())


MAX_HISTORY = 6

def get_context():
    return [messages[0]] + messages[-MAX_HISTORY:]

def clear_memory():
    global messages

    messages = [
        {"role": "system", "content": system_prompt}
    ]

    save_memory([])

def ask_model(user_input: str) -> str:
    messages.append({"role": "user", "content": user_input})
    
    log_message("User", user_input)

    response = ollama.chat(
    model="mistral",
    messages=get_context()
    )

    assistant_response = response["message"]["content"]
    
    log_message("Eclipse", assistant_response)

    messages.append({
        "role": "assistant",
        "content": assistant_response
    })

    if should_save_message(user_input):
        save_memory(messages[1:])

    return assistant_response