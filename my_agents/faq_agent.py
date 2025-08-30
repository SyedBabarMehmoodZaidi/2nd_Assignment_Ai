from agents import Agent
from my_config.gemini_config import GEMINI_MODEL

# Predefined FAQ data
faq_data = {
    "what is your name?": "I am FAQ Bot, your virtual assistant.",
    "who created you?": "I was created using the OpenAI Agent SDK for an assignment.",
    "what can you do?": "I can answer a set of predefined frequently asked questions.",
    "how are you?": "I’m just a bot, but I’m here and ready to help you!",
    "what is openai?": "OpenAI is an AI research company that develops models like me.",
}

# Custom handler function
def faq_handler(question: str) -> str:
    answer = faq_data.get(question.lower())
    if answer:
        return answer
    return "❌ Sorry, I can only answer predefined questions."

# Agent wrapper
faq_agent = Agent(
    name="FAQ Bot",
    instructions="You are a helpful FAQ bot. Only answer predefined questions clearly and politely.",
    model=GEMINI_MODEL,   # <-- tum Gemini ya GPT dono use kar sakte ho
    tools=[],
)
