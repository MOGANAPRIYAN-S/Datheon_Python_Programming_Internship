import json
import re

# Load FAQ data
with open("faqs.json", "r") as file:
    faqs = json.load(file)

print("====================================")
print("       PYTHON CHATBOT ASSISTANT")
print("====================================")
print("Welcome! Type 'help' for options.")
print("Type 'bye' to exit.")

while True:

    user_input = input("\nYou: ").lower().strip()

    # Exit command
    if re.search(r"\b(bye|exit|quit)\b", user_input):
        print("Bot: Goodbye! Have a nice day!")
        break

    # Greeting
    elif re.search(r"\b(hello|hi|hey)\b", user_input):
        print("Bot:", faqs.get("hello"))

    # Keyword matching
    else:
        found = False

        for keyword, response in faqs.items():

            if re.search(r"\b" + re.escape(keyword) + r"\b", user_input):
                print("Bot:", response)
                found = True
                break

        # Unknown question
        if not found:
            print("Bot: Sorry, I don't understand. Type 'help' for options.")