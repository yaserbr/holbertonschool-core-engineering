from pathlib import Path


def save_markdown_file(file_path: str, content: str) -> str:
    try:
        path = Path(file_path)

        path.parent.mkdir(parents=True, exist_ok=True)

        path.write_text(content, encoding="utf-8")

        return f"File saved successfully: {path}"

    except OSError as e:
        return f"Error saving file: {e}"
