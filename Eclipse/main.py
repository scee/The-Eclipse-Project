from core.brain import ask_model


while True:
    user = input("You: ")

    if user.lower() in ["exit", "quit"]:
        break

    answer = ask_model(user)
    print("\nEclipse:", answer)