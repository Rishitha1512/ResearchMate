# ResearchMate 📚

**ResearchMate** is an AI-powered research reading assistant built using Streamlit, Google Gemini and LangChain.

It helps students and researchers understand academic concepts, organise research reading, estimate reading time and generate basic APA-style references.

Users provide their own Gemini API key to interact with the assistant.

## ✨ Features

- **AI-powered conversations:** Ask questions about academic reading, research concepts and study topics.
- **Reading time estimation:** Estimates how long a given text will take to read using a custom Python tool.
- **APA citation generator:** Creates basic APA-style references using the author's name, publication year and title.
- **Conversation memory:** Maintains relevant context from previous messages during a chat session.
- **Tool usage visibility:** Displays which custom tools were called and their results.
- **Clear chat:** Allows users to reset their conversation.
- **Bring Your Own API Key:** Visitors provide their own Gemini API key.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | User interface |
| Google Gemini | Large language model |
| LangChain | Model integration and tool calling |
| LangChain Core | Custom Python tools and messages |

## 🔧 Custom Python Tools

ResearchMate uses two custom tools:

### 1. Reading Time Calculator

- Accepts a text input.
- Counts the number of words.
- Estimates reading duration at 200 words per minute.
- Returns the word count and estimated reading time.

### 2. APA Citation Formatter

- Accepts an author, publication year and title.
- Validates the supplied information.
- Generates a basic APA-style reference entry.

## 🧠 How It Works

1. The visitor enters their Gemini API key.
2. The visitor asks a question through the Streamlit chat interface.
3. LangChain sends the conversation to Gemini with the available custom tools.
4. Gemini decides whether a tool is needed.
5. If requested, the corresponding Python tool executes and returns its result.
6. Gemini uses the result to generate a response.
7. Conversation history is maintained during the session.

## 📁 Project Structure

```text
ResearchMate/
│
├── app.py
├── assistant_core.py
├── tools.py
├── test_tools.py
├── requirements.txt
├── tests.md
├── README.md
└── .gitignore
```

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd researchmate
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows Git Bash:

```bash
source .venv/Scripts/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the application

```bash
streamlit run app.py
```

### 6. Enter your Gemini API key

Open the application in your browser and enter your API key in the sidebar.

Get a key from [Google AI Studio](https://aistudio.google.com/apikey).

## 🧪 Testing

The project includes tests for:

- Reading time estimation.
- APA citation generation.
- Invalid tool inputs.
- Normal AI conversations.
- Conversation memory.
- Tool selection and execution.

See [tests.md](tests.md) for the test cases and results.

## 🌐 Deployment

The application is deployed using Streamlit Community Cloud.

**Live Application:** ADD_YOUR_STREAMLIT_APP_URL_HERE

**GitHub Repository:** ADD_YOUR_GITHUB_REPOSITORY_URL_HERE

## 🔐 API Key Security

- Visitors provide their own Gemini API key.
- The application does not hardcode API keys.
- API keys are not committed to the GitHub repository.
- The application does not intentionally save API keys to a file or database.

## 📌 Limitations

- APA citation generation is a basic formatter and does not independently verify publication information.
- Reading time is an estimate based on 200 words per minute.
- AI-generated responses may occasionally contain inaccuracies.

## 👩‍💻 Author

Built as part of an Applied AI Engineering project.
