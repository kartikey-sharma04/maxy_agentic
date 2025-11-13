import random
import datetime

# Enhanced professional greetings for MAX
FALLBACK_GREETINGS = [
    "Hello, I'm MAX — ready to help you achieve your goals today! 🎯",
    "Welcome! MAX here, ready to make your work easier and faster! ⚡",
    "Good to see you! MAX is here to support your ideas! 💡",
    "Hi there! MAX is ready to assist you with anything you need! 🤖",
    "Hello! MAX here, let's make progress together! 🚀",
    "Welcome back! MAX is ready to make your day more productive! 📈",
    "Good day! MAX here, your partner for smart solutions! 🧠",
    "Hi! MAX is here to make things simple and clear for you! ✨",
    "MAX is online — let's start something amazing today! 🌟",
    "Hello! MAX is ready to help you find the answers you need! 🔍"
]

# Time-based greetings
CONTEXTUAL_GREETINGS = {
    'morning': [
        "Good morning! MAX here, ready to energize your day! ☀️🔋",
        "Rise and shine! MAX is ready to tackle today's challenges! 🌅💪"
    ],
    'afternoon': [
        "Good afternoon! MAX here, fully powered and ready! ⚡",
        "Afternoon! Let's make the most of these productive hours! 🕐✨"
    ],
    'evening': [
        "Good evening! MAX ready for some productive evening work! 🌆💼",
        "Evening! MAX here to help wrap up or start new projects! 🌇🎯"
    ]
}

def get_greeting():
    """Get a time-based greeting from MAX"""
    current_hour = datetime.datetime.now().hour
    
    if 5 <= current_hour < 12:
        return random.choice(CONTEXTUAL_GREETINGS.get('morning', FALLBACK_GREETINGS))
    elif 12 <= current_hour < 17:
        return random.choice(CONTEXTUAL_GREETINGS.get('afternoon', FALLBACK_GREETINGS))
    elif 17 <= current_hour < 22:
        return random.choice(CONTEXTUAL_GREETINGS.get('evening', FALLBACK_GREETINGS))
    else:
        return random.choice(FALLBACK_GREETINGS)
