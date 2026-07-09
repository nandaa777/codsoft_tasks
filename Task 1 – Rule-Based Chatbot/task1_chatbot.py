"""
CodSoft AI Internship - Task 1
Rule-Based Chatbot
Author: Nanda Maheshwar Reddy
Description: A chatbot that responds to user inputs using pattern matching (re module).
"""

import re
import random
from datetime import datetime


RULES = [
    {
        "patterns": [r"\b(hi|hello|hey|howdy|greetings|good morning|good evening|good afternoon)\b"],
        "responses": [
            "Hey there! I'm CodBot 🤖 — a rule-based AI chatbot. Ask me anything!",
            "Hello! Great to meet you. What's on your mind?",
            "Hi! I'm here and ready to chat. What can I help you with?"
        ]
    },
    {
        "patterns": [r"\b(how are you|how do you do|how's it going|you okay|you good)\b"],
        "responses": [
            "I'm just a bunch of if-else rules, so I'm always great! 😄 How about you?",
            "Running at 100% efficiency! Thanks for asking. How are you?"
        ]
    },
    {
        "patterns": [r"\b(what can you do|your capabilities|help me|what do you know|features)\b"],
        "responses": [
            "I can chat, answer FAQs, tell jokes, explain AI concepts, and more! I work using pattern matching — no ML, pure logic 🧠",
            "I'm a rule-based bot! I understand greetings, jokes, AI questions, and general chit-chat. Try me!"
        ]
    },
    {
        "patterns": [r"\b(joke|make me laugh|something funny|tell.*joke|funny)\b"],
        "responses": [
            "Why don't scientists trust atoms? Because they make up everything! 😂",
            "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads. 🍫",
            "Why do programmers prefer dark mode? Because light attracts bugs! 🐛"
        ]
    },
    {
        "patterns": [r"\b(what is ai|explain ai|artificial intelligence|define ai|about ai)\b"],
        "responses": [
            "AI stands for Artificial Intelligence — the simulation of human intelligence by machines. It includes ML, NLP, computer vision, and more!",
            "Artificial Intelligence enables machines to mimic human thinking, learning, and decision-making."
        ]
    },
    {
        "patterns": [r"\b(machine learning|deep learning|neural network|ml|dl)\b"],
        "responses": [
            "Machine Learning is a subset of AI where models learn from data! Deep Learning uses multi-layer neural networks.",
            "Great topic! ML algorithms like decision trees, SVMs, and neural networks power most of today's AI apps."
        ]
    },
    {
        "patterns": [r"\b(your name|who are you|what are you|introduce yourself)\b"],
        "responses": [
            "I'm CodBot — a rule-based chatbot built for the CodSoft AI Internship Task 1!",
            "My name is CodBot! I use pattern matching to respond. No fancy ML here!"
        ]
    },
    {
        "patterns": [r"\b(weather|temperature|rain|sunny|forecast)\b"],
        "responses": [
            "I'm a rule-based bot with no internet access — try a weather app for live updates! ☀️🌧️"
        ]
    },
    {
        "patterns": [r"\b(python|java|javascript|coding|programming|code)\b"],
        "responses": [
            "I love talking about programming! Python is top for AI/ML, JavaScript powers the web. What's your fave?",
            "Python is the #1 language for AI projects. Are you using it for this internship?"
        ]
    },
    {
        "patterns": [r"\b(sad|upset|depressed|not okay|not good|bad day)\b"],
        "responses": [
            "I'm sorry to hear that 😔 Every bad day ends. I hope things get better soon!",
            "Sending good vibes your way! 💙 I'm here to listen."
        ]
    },
    {
        "patterns": [r"\b(happy|great|awesome|wonderful|amazing|excited)\b"],
        "responses": [
            "That's wonderful! 😄 Your good mood is contagious!",
            "Love the energy! What's making today so good?"
        ]
    },
    {
        "patterns": [r"\b(time|what time|current time|date today|today's date)\b"],
        "responses": [
            f"The current date and time is: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        ]
    },
    {
        "patterns": [r"\b(thank|thanks|thank you|ty|thx)\b"],
        "responses": [
            "You're very welcome! 😊 Anything else I can help with?",
            "Happy to help! Feel free to ask anytime."
        ]
    },
    {
        "patterns": [r"\b(bye|goodbye|see you|later|exit|quit|take care)\b"],
        "responses": [
            "Goodbye! It was great chatting with you 👋",
            "See you later! Hope I was helpful. Bye! 😊",
            "Take care! Until next time 🤖"
        ]
    },
]

FALLBACKS = [
    "Hmm, I didn't quite catch that. Could you rephrase? 🤔",
    "I'm a rule-based bot — I might not understand everything. Try asking about AI, jokes, or greetings!",
    "I'm not sure how to respond to that yet. Try 'What can you do?' to see my features!",
    "Interesting! But that's outside my rulebook for now. My developer is still adding rules 😅"
]


def get_response(user_input: str) -> str:
    """Match user input against rules and return a response."""
    text = user_input.lower().strip()
    for rule in RULES:
        for pattern in rule["patterns"]:
            if re.search(pattern, text, re.IGNORECASE):
                return random.choice(rule["responses"])
    return random.choice(FALLBACKS)


def chat():
    """Main chat loop."""
    print("=" * 50)
    print("  CodBot — Rule-Based Chatbot (CodSoft Task 1)")
    print("=" * 50)
    print("CodBot: Hey! I'm CodBot 🤖 Type 'bye' to exit.\n")

    while True:
        try:
            user_input = input("You: ").strip()
            if not user_input:
                continue
            response = get_response(user_input)
            print(f"CodBot: {response}\n")
            if re.search(r"\b(bye|goodbye|exit|quit)\b", user_input, re.IGNORECASE):
                break
        except KeyboardInterrupt:
            print("\nCodBot: Goodbye! 👋")
            break


if __name__ == "__main__":
    chat()
