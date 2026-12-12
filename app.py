"""Streamlit interface for ResearchMate."""

import streamlit as st

import assistant_core


# ---- Page configuration ----

st.set_page_config(
    page_title="ResearchMate",
    page_icon="📚",
    layout="centered"
)


# ---- Page heading ----

st.title("📚 ResearchMate")

st.caption(
    "Your AI research reading assistant. "
    "Understand, organise and explore academic reading."
)


# ---- API key input ----

st.sidebar.title("Settings")

api_key = st.sidebar.text_input(
    "Your Gemini API key",
    type="password",
    help="Get your free API key from Google AI Studio."
)

st.sidebar.caption(
    "Your API key is used for this session and is not saved by this app."
)

st.sidebar.markdown(
    "[Get a Gemini API key](https://aistudio.google.com/apikey)"
)


# ---- Clear chat ----

if st.sidebar.button("🗑️ Clear chat", use_container_width=True):

    st.session_state.pop("chat", None)
    st.session_state.pop("history", None)

    st.rerun()


# ---- Welcome information ----

st.markdown(
    """
    ### Welcome to ResearchMate!

    I can help you with:

    - Understanding research concepts.
    - Estimating academic reading time.
    - Creating basic APA-style references.
    - Organising your research reading.

    **Try asking:**
    - How long will this paragraph take to read?
    - Create an APA citation for my research paper.
    - Explain what RAG means in simple terms.
    """
)


# ---- Initialise chat memory ----

if "chat" not in st.session_state:
    st.session_state.chat = []

if "history" not in st.session_state:
    st.session_state.history = []


# ---- Display previous messages ----

for role, message, used in st.session_state.chat:

    with st.chat_message(role):

        st.write(message)

        if used:

            with st.expander("🛠️ Tools used"):

                for item in used:

                    st.markdown(
                        f"**{item['tool']}**"
                    )

                    st.caption(
                        f"Input: {item['args']}"
                    )

                    st.caption(
                        f"Result: {item['result'][:300]}"
                    )


# ---- Chat interface ----

if not api_key.strip():

    st.info(
        "Please enter your Gemini API key in the sidebar "
        "to start chatting."
    )

else:

    question = st.chat_input(
        "Ask ResearchMate anything about research..."
    )

    if question:

        # Display and store user message.
        st.session_state.chat.append(
            ("user", question, None)
        )

        try:

            with st.spinner("ResearchMate is thinking..."):

                llm = assistant_core.make_llm(api_key.strip())

                answer, used, new_history = (
                    assistant_core.run_turn(
                        llm,
                        st.session_state.history,
                        question
                    )
                )

                st.session_state.history = new_history

        except Exception as error:

            answer = (
                f"Something went wrong ({type(error).__name__}). "
                "Please check your API key and try again."
            )

            used = []

        # Store assistant response and tool usage.
        st.session_state.chat.append(
            ("assistant", answer, used)
        )

        # Refresh the page to display the new messages.
        st.rerun()
