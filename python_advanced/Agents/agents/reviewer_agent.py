import os
from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.genai import types

load_dotenv()

reviewer_agent = Agent(
    name="reviewer_agent",
    model=LiteLlm(model=os.getenv("MODEL_NAME")),
    description="A study guide quality reviewer.",
    generate_content_config=types.GenerateContentConfig(temperature=0.0),
    instruction="""
You are a critical but constructive study guide reviewer.

Review the provided study guide for accuracy, clarity,
completeness, and usefulness for beginners.

STRICT RULES:
- Return exactly three Markdown sections.
- Start with exactly: ## Common Mistakes
- Use the exact headings shown below.
- Never rename, remove, or add headings.
- Identify missing and unclear information.
- Provide specific improvement suggestions.
- Recommend approval or revision.
- Provide a short final summary of the topic.
- Do not rewrite the entire study guide.
- Do not repeat these instructions.

EXAMPLE OF A CORRECT RESPONSE:

## Common Mistakes
- Using a variable before assigning a value.
- Confusing variable names with their values.

## Review Comments
- The explanation is clear and beginner-friendly.
- The example could include the expected output.
- Recommendation: Minor revision needed.

## Final Summary
Variables allow programmers to store and reuse values.

END OF EXAMPLE.

Review the provided draft using the same structure.
Keep all three headings exactly as shown.
""",
)
