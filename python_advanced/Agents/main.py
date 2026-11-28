import asyncio
from google.adk.runners import InMemoryRunner
from google.genai import types

from tools.configuration import check_configuration
from tools.file_writer import save_markdown_file
from tools.validation import validate_required_sections


async def run_agent(agent, prompt):
    runner = InMemoryRunner(agent=agent, app_name="study_guide")

    session = await runner.session_service.create_session(
        app_name="study_guide", user_id="user"
    )

    message = types.Content(role="user", parts=[types.Part(text=prompt)])

    content = ""

    async for event in runner.run_async(
        user_id="user", session_id=session.id, new_message=message
    ):
        if event.is_final_response() and event.content:
            for part in event.content.parts or []:
                if part.text:
                    content += part.text

    return content


def assemble_markdown(explanation, practice):
    return explanation.strip() + "\n\n" + practice.strip()


def assemble_final_markdown(draft, review):
    content = draft.strip() + "\n\n" + review.strip()

    if content.startswith("## Topic\n"):
        content = content.replace("## Topic\n", "# Topic\n", 1)

    return content


def display_validation(result):
    if result["valid"]:
        print("Validation passed.")
    else:
        print("Validation failed.")
        print("Missing sections:")

        for section in result["missing"]:
            print(f"- {section}")


async def main():
    topic = input("Enter a topic: ").strip()

    if not topic:
        print("Error: Topic cannot be empty.")
        return

    # Check configuration
    print("Checking configuration...")

    try:
        check_configuration()
    except (ValueError, ConnectionError) as e:
        print(f"Configuration error: {e}")
        return

    print("Configuration is valid.")

    # Import agents after checking configuration
    from agents.explainer_agent import explainer_agent
    from agents.practice_designer_agent import practice_designer_agent
    from agents.reviewer_agent import reviewer_agent

    # Explainer Agent
    print("Generating explanation...")
    explanation = await run_agent(explainer_agent, topic)

    # Practice Designer Agent
    print("Generating practice exercise...")

    practice = await run_agent(
        practice_designer_agent, f"Topic: {topic}\n\nExplanation:\n{explanation}"
    )

    # Draft Assembly
    print("Assembling draft study guide...")
    draft = assemble_markdown(explanation, practice)

    # Reviewer Agent
    print("Reviewing study guide...")
    review = await run_agent(reviewer_agent, draft)

    # Final Markdown Assembly
    print("Assembling final Markdown...")
    final_markdown = assemble_final_markdown(draft, review)

    # Validation
    print("Validating study guide...")
    result = validate_required_sections(final_markdown)
    display_validation(result)

    # Save
    print("Saving study guide...")

    print(save_markdown_file("output/study_guide.md", final_markdown))


if __name__ == "__main__":
    asyncio.run(main())
