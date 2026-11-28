import asyncio
from google.adk.runners import InMemoryRunner
from google.genai import types
from agents.explainer_agent import explainer_agent


async def main():
    topic = input("Enter a topic: ")

    runner = InMemoryRunner(agent=explainer_agent, app_name="study_guide")

    session = await runner.session_service.create_session(
        app_name="study_guide", user_id="user"
    )

    message = types.Content(role="user", parts=[types.Part(text=topic)])

    async for event in runner.run_async(
        user_id="user", session_id=session.id, new_message=message
    ):
        if event.is_final_response() and event.content:
            for part in event.content.parts:
                if part.text:
                    print(part.text)


if __name__ == "__main__":
    asyncio.run(main())
