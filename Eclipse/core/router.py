from skills.web_search import web_search
from core.brain import ask_model, clear_memory


def route_request(user_input: str):
    lowered = user_input.lower()

    if lowered.startswith("/search "):
        query = user_input.replace("/search ", "")
        return web_search(query)

    if lowered == "/clear":
        clear_memory()
        return "Memory cleared."

    return ask_model(user_input)