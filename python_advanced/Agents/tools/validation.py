REQUIRED_SECTIONS = [
    "Topic",
    "Simple Explanation",
    "Key Concepts",
    "Example",
    "Practice Exercise",
    "Common Mistakes",
    "Review Comments",
    "Final Summary",
]


def validate_required_sections(markdown: str) -> dict:
    missing = []

    headings = [
        line.lstrip("#").strip()
        for line in markdown.splitlines()
        if line.startswith("#")
    ]

    for section in REQUIRED_SECTIONS:
        if section not in headings:
            missing.append(section)

    return {
        "valid": len(missing) == 0,
        "missing": missing
    }