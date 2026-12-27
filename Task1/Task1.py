import random
responses = [
    "Yes, definitely!",
    "Ask again later.",
    "No chance.",
    "It is certain!",
    "Maybe!",
    "Don't count on it.",
    "Absolutely yes!",
    "The future is unclear."
]

print("Welcome to the Magic 8-Ball!")
print("Ask the universe a question.")
print("Type 'quit' to exit.\n")

while True:
    question = input("Ask your question: ")
    if question.lower() == "quit":
        print("Goodbye! Thanks for playing!")
        break
    answer = random.choice(responses)

    print("Magic 8-Ball says:", answer)
    print()