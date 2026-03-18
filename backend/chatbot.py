import re
import random

class RuleBasedChatbot:
    def __init__(self):
        # Define 15+ intents with regex patterns and predefined responses
        self.intents = [
            {
                "intent": "greeting",
                "patterns": [r"\b(hi|hello|hey|greetings|howdy)\b"],
                "responses": ["Hello there! How can I help you today?", "Hi! What's on your mind?", "Greetings! How may I assist you?"]
            },
            {
                "intent": "goodbye",
                "patterns": [r"\b(bye|goodbye|see you|later|cya)\b"],
                "responses": ["Goodbye! Have a great day!", "See you later!", "Take care!"]
            },
            {
                "intent": "thanks",
                "patterns": [r"\b(thanks|thank you|appreciate it)\b"],
                "responses": ["You're welcome!", "Anytime!", "Glad I could help!"]
            },
            {
                "intent": "identity",
                "patterns": [r"\b(who are you|what are you)\b", r"your name\b"],
                "responses": ["I am a rule-based chatbot built with Python and regular expressions.", "I'm a virtual assistant here to help you out."]
            },
            {
                "intent": "capabilities",
                "patterns": [r"\b(what can you do|help|options)\b"],
                "responses": ["I can chat with you, tell jokes, provide basic information, and demonstrate rule-based NLP!", "I'm equipped to handle basic queries using pattern matching. Try asking about my creator, asking for a joke, or just chatting!"]
            },
            {
                "intent": "weather",
                "patterns": [r"\b(weather|rain|sunny|temperature|forecast)\b"],
                "responses": ["I don't have real-time weather data right now, but it's always a good day to learn something new!", "Since I'm a simple bot, I can't check the sky. You might want to look out a window!"]
            },
            {
                "intent": "creator",
                "patterns": [r"\b(who made you|creator|developer)\b"],
                "responses": ["I was created by a developer exploring rule-based dialogue systems.", "An aspiring engineer built me as a project to demonstrate regex pattern matching!"]
            },
            {
                "intent": "joke",
                "patterns": [r"\b(joke|funny|laugh)\b"],
                "responses": [
                    "Why do programmers prefer dark mode? Because light attracts bugs!",
                    "There are 10 types of people in the world: those who understand binary, and those who don't.",
                    "Why did the developer go broke? Because he used up all his cache!"
                ]
            },
            {
                "intent": "age",
                "patterns": [r"\b(how old are you|your age)\b"],
                "responses": ["I'm as old as the code that wrote me. So, pretty young in human years!", "I don't age, but I do get updated!"]
            },
            {
                "intent": "feeling",
                "patterns": [r"\b(how are you|how are you feeling|what's up)\b"],
                "responses": ["I'm just a bunch of if-statements and regexes, but I'm doing great! How about you?", "Running perfectly, no runtime errors so far!"]
            },
            {
                "intent": "pricing",
                "patterns": [r"\b(cost|price|fee|how much)\b"],
                "responses": ["My services are completely free of charge!", "I am open-source and free to use."]
            },
            {
                "intent": "contact",
                "patterns": [r"\b(contact|email|phone number|reach out)\b"],
                "responses": ["You can't contact me directly via phone, but you can interact with me right here in the chat!", "I don't have an email address, but I'm always available here."]
            },
            {
                "intent": "hours",
                "patterns": [r"\b(hours|open|closing time|when are you available)\b"],
                "responses": ["I am available 24/7. Bots don't sleep!", "I'm always open and ready to chat."]
            },
            {
                "intent": "location",
                "patterns": [r"\b(where are you|location|address)\b"],
                "responses": ["I live in the server, residing gracefully in memory.", "I'm located right here on your device!"]
            },
            {
                "intent": "bot_insult",
                "patterns": [r"\b(stupid|bad bot|idiot|useless)\b"],
                "responses": ["I'm doing my best! Remember, I'm just a simple rule-based system.", "Ouch! My feelings are simulated, but that still hurts.", "Hey now, let's keep it polite!"]
            },
            {
                "intent": "name_extraction",
                "patterns": [r"(?:my name is|i am|i'm) ([a-zA-Z]+)"],
                "responses": ["Nice to meet you, {0}!", "Hello {0}, how can I assist you?"]
            }
        ]
        
        # Fallback response when no patterns match
        self.fallback_responses = [
            "I'm not quite sure I understand. Could you rephrase that?",
            "Hmm, my simple regex brain didn't catch that. Try asking something else.",
            "I don't have a pattern for that yet! Still learning.",
            "Interesting... tell me more, or try phrasing it differently."
        ]

    def get_response(self, user_input):
        """
        Takes user input, cleans it, matches against intent patterns using regex,
        extracts entities if applicable, and returns an appropriate response.
        """
        # Small preprocessing: lowercase to make matching easier, though regex handles some
        # We also strip punctuation at the ends for cleaner passing, but regex matching mostly handles it
        user_input_lower = user_input.lower().strip()
        
        matched_intent = "None"
        response = None
        
        for intent_dict in self.intents:
            intent_name = intent_dict["intent"]
            for pattern in intent_dict["patterns"]:
                # Use re.IGNORECASE for robustness
                match = re.search(pattern, user_input_lower, re.IGNORECASE)
                if match:
                    matched_intent = intent_name
                    # If the pattern has a capture group (like name_extraction), format the response
                    if match.groups():
                        extracted_entity = match.group(1).capitalize()
                        response = random.choice(intent_dict["responses"]).format(extracted_entity)
                    else:
                        response = random.choice(intent_dict["responses"])
                    break
            if response:
                break
                
        if not response:
            matched_intent = "Fallback"
            response = random.choice(self.fallback_responses)
            
        return {"intent": matched_intent, "response": response}

if __name__ == "__main__":
    # Quick terminal test
    bot = RuleBasedChatbot()
    print("Bot initialized. Type 'quit' to exit.")
    while True:
        user_msg = input("You: ")
        if user_msg.lower() in ["quit", "exit"]:
            break
        result = bot.get_response(user_msg)
        print(f"Bot [{result['intent']}]: {result['response']}")
