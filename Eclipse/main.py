from core.brain import ask_model, clear_memory
from skills.web_search import web_search
from core.router import route_request



while True:
    user = input("You: ")

    if user.lower() in ["exit", "quit"]:
        break

    response = route_request(user)

    if isinstance(response, list):
        print("\nEclipse Search Results:\n")

        for result in response:
            print(f"- {result['title']}")
            print(result["body"])
            print(result["href"])
            print()

    else:
        print("\nEclipse:", response)