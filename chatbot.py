import json
import random
from difflib import get_close_matches

# Load the intents file
def load_intents(file_path='intents.json'):
    with open(file_path, 'r') as file:
        return json.load(file)

data = load_intents()

def get_response(user_input):
    user_input = user_input.lower()
    
    for intent in data['intents']:
        for pattern in intent['patterns']:
            # Simple exact match or containment check
            if pattern.lower() in user_input:
                return random.choice(intent['responses'])
    
    # Fallback for close matches (simple fuzzy logic)
    all_patterns = []
    tag_map = {}
    for intent in data['intents']:
        for pattern in intent['patterns']:
            all_patterns.append(pattern.lower())
            tag_map[pattern.lower()] = intent['tag']

    # Find close match
    match = get_close_matches(user_input, all_patterns, n=1, cutoff=0.6)
    if match:
        matched_tag = tag_map[match[0]]
        for intent in data['intents']:
            if intent['tag'] == matched_tag:
                return random.choice(intent['responses'])

    return "I'm sorry, I don't understand. Can you rephrase?"

if __name__ == "__main__":
    print("Chatbot is running! Type 'quit' to exit.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "quit":
            break
        response = get_response(user_input)
        print("Bot:", response)