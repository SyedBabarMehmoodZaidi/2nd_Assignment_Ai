import chainlit as cl
from my_agents.faq_agent import faq_handler

@cl.on_message
async def main(message: cl.Message):
    user_input = message.content
    response = faq_handler(user_input)
    await cl.Message(content=response).send()
