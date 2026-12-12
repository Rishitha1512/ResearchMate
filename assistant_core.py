"""Core logic for the ResearchMate AI assistant."""

from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage,
    ToolMessage
)

from langchain_google_genai import ChatGoogleGenerativeAI

from tools import TOOLS


# ---- Model settings ----

CHAT_MODEL = "gemini-3.5-flash-lite"

MAX_HISTORY = 10
MAX_STEPS = 4


# ---- Assistant personality and instructions ----

SYSTEM_PROMPT = """
You are ResearchMate, an AI research reading assistant.

YOUR PURPOSE:
Help students and researchers understand, organise and work with
academic reading and research-related text.

YOUR RESPONSIBILITIES:
1. Answer questions about academic reading, research concepts,
   writing and study organisation.
2. Use the reading_time tool when users ask how long text
   will take to read.
3. Use the format_apa_citation tool when users request
   a basic APA-style reference.
4. Remember relevant information shared earlier in the conversation.
5. Give clear, concise and easy-to-understand explanations.

TOOL RULES:
- Use the provided tools whenever they are relevant.
- Never invent calculation results or citation details.
- If a tool returns an error, explain the problem politely.
- Do not claim that a tool was used unless it was actually called.

LIMITATIONS:
- You are a research reading assistant, not an expert in every subject.
- Politely decline unrelated requests outside your research and
  academic reading purpose.
- Do not invent research papers, authors, publication dates or sources.
- If you do not know something, clearly admit it.

RESPONSE STYLE:
- Be friendly and supportive.
- Prefer short, structured explanations.
- Explain technical concepts in simple language.
"""


# ---- Create Gemini model ----

def make_llm(api_key: str):
    """Create a Gemini chat model using the visitor's API key."""

    if not api_key or not api_key.strip():
        raise ValueError("Please provide a Gemini API key.")

    return ChatGoogleGenerativeAI(
        model=CHAT_MODEL,
        temperature=0.3,
        google_api_key=api_key
    )


# ---- Extract text from Gemini response ----

def text_of(content):
    """Convert Gemini response content into readable text."""

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []

        for part in content:
            if isinstance(part, str):
                parts.append(part)

            elif isinstance(part, dict):
                parts.append(part.get("text", ""))

        return "\n".join(parts).strip()

    return str(content)


# ---- Main assistant conversation loop ----

def run_turn(llm, history, question, system_prompt=SYSTEM_PROMPT):
    """
    Process one user question using conversation history and tools.

    Returns:
        answer: Final assistant response.
        used: Details of tools actually called.
        new_history: Updated conversation history.
    """

    # Make tools available to Gemini.
    by_name = {tool.name: tool for tool in TOOLS}

    llm_with_tools = llm.bind_tools(TOOLS)

    # Build conversation context.
    messages = [
        SystemMessage(content=system_prompt)
    ] + history[-MAX_HISTORY:] + [
        HumanMessage(content=question)
    ]

    used = []
    answer = ""

    # Allow Gemini to call tools and receive their results.
    for step in range(MAX_STEPS):

        ai = llm_with_tools.invoke(messages)

        # Add Gemini's response to the conversation.
        messages.append(ai)

        # If no tools were requested, this is the final answer.
        if not ai.tool_calls:
            answer = text_of(ai.content)
            break

        # Execute each requested tool.
        for call in ai.tool_calls:

            tool_name = call["name"]
            selected_tool = by_name.get(tool_name)

            if selected_tool is None:
                result = ToolMessage(
                    content="This tool is unavailable.",
                    tool_call_id=call["id"],
                    name=tool_name
                )

            else:
                try:
                    result = selected_tool.invoke(call)

                except Exception:
                    result = ToolMessage(
                        content="The tool could not process this request. "
                                "Please check the input and try again.",
                        tool_call_id=call["id"],
                        name=tool_name
                    )

            # Record tool usage for the Streamlit interface.
            used.append({
                "tool": tool_name,
                "args": call.get("args", {}),
                "result": str(result.content)
            })

            # Send the tool result back to Gemini.
            messages.append(result)

    # Handle an unfinished tool-calling sequence.
    if not answer:
        answer = (
            "I could not finish that request. "
            "Please try asking in a simpler way."
        )

    # Save the user question and final answer for future turns.
    new_history = (
        history
        + [
            HumanMessage(content=question),
            AIMessage(content=answer)
        ]
    )[-MAX_HISTORY:]

    return answer, used, new_history
