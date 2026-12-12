"""Custom Python tools for ResearchMate."""

from langchain_core.tools import tool


@tool
def reading_time(text: str) -> str:
    """Estimate how many minutes it takes to read supplied research text at 200 words per minute."""

    if not text or not text.strip():
        return "Could not estimate reading time: the text is empty."

    words = len(text.split())

    minutes = max(1, round(words / 200))

    return (
        f"The text contains {words} words. "
        f"Estimated reading time: {minutes} minute(s) "
        f"at 200 words per minute."
    )


@tool
def format_apa_citation(author: str, year: int, title: str) -> str:
    """Create a basic APA-style reference entry using the supplied author, publication year and title."""

    if not author or not author.strip():
        return "Could not format citation: author is missing."

    if not isinstance(year, int) or year < 1000 or year > 9999:
        return "Could not format citation: enter a valid four-digit year."

    if not title or not title.strip():
        return "Could not format citation: title is missing."

    citation = f"{author.strip()} ({year}). {title.strip()}."

    return f"Basic APA-style reference: {citation}"


# Register the tools so the assistant can use them.

TOOLS = [
    reading_time,
    format_apa_citation
]
