import os
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

load_dotenv()
explainer_agent = Agent(
    name="explainer_agent",
    model=LiteLlm(model=os.getenv("MODEL_NAME")),
    description="A programming teacher for beginners.",
    instruction="""
    You are a programming teacher for beginners.

    For each topic provided by the user, return:
    1. A short explanation.
    2. A list of key concepts.
    3. One simple example.

    Use Markdown formatting and simple language.
    """,
)
