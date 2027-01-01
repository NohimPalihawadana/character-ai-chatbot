# Character AI Chatbot

An interactive AI-powered chatbot that allows users to have conversations with different fictional-character-inspired personas using the OpenAI API.

Users can select a character, interact with it through a chat interface, and maintain conversational context throughout the session.

## Application Screenshots

### Main Interface

![Main Chatbot Interface](screenshots/Initial Screen.png)

### Character Selection

![Character Selection](screenshots/Character Selection.png)

### Example Conversation

![Example Conversation](screenshots/Example Conversation.png)

## Features

- **Multiple AI Personas:** Choose between Sherlock Holmes, Tony Stark, Yoda, Hermione Granger, and Sleepy Cat.
- **Interactive Chat Interface:** Communicate with characters through a Streamlit application.
- **Context-Aware Conversations:** Maintains conversation history so characters can respond with awareness of previous messages.
- **Character Switching:** Switch between different personas.
- **Conversation Reset:** Clear the current conversation and start again.
- **Conversation Management:** Limits the conversation history sent to the API.
- **Secure API Configuration:** Loads API credentials from environment variables.
- **Error Handling:** Handles common API errors, including authentication failures, rate limits, and timeouts.
- **Automated Testing:** Includes unit tests using pytest and mocked API responses.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| OpenAI Python SDK | Communication with the OpenAI API |
| OpenAI Responses API | AI-generated responses |
| python-dotenv | Environment variable management |
| pytest | Automated testing |

## Project Structure

```text
character-ai-chatbot/
│
├── app.py
│
├── chatbot/
│   ├── __init__.py
│   ├── config.py
│   ├── personas.py
│   └── openai_service.py
│
├── tests/
│   ├── __init__.py
│   ├── test_personas.py
│   └── test_openai_service.py
│
├── screenshots/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### Architecture

The application follows a modular structure with separate responsibilities:

- `app.py`: Manages the Streamlit interface, user interactions, and session state.
- `chatbot/personas.py`: Defines the available character personas and their system prompts.
- `chatbot/config.py`: Handles application configuration and API credentials.
- `chatbot/openai_service.py`: Manages OpenAI client creation, API requests, and error handling.
- `tests/`: Contains automated tests for application components.

## Installation and Setup

### Prerequisites

- Python 3.12 or later
- An OpenAI API key
- Git

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/character-ai-chatbot.git
cd character-ai-chatbot
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory.

Copy the contents of `.env.example` into `.env` and configure your API key:

```env
OPENAI_API_KEY=your_actual_openai_api_key
OPENAI_MODEL=gpt-4o-mini
```

Replace the placeholder with your actual OpenAI API key.


### 5. Run the application

```bash
streamlit run app.py
```

The application should open in your browser at:

`http://localhost:8501`

## Running Tests

Run the automated test suite using:

```bash
python -m pytest -v
```

The tests cover:

- Persona catalogue validation.
- Persona configuration and retrieval.
- Handling of unknown personas.
- Response generation using a mocked OpenAI client.

## Configuration

The application uses environment variables for API configuration.

| Variable | Description |
|---|---|
| `OPENAI_API_KEY` | Your OpenAI API key |
| `OPENAI_MODEL` | The OpenAI model used for response generation |

The default model is `gpt-4o-mini`.

## Future Improvements

Potential improvements for future versions include:

- Persistent conversation storage.
- Custom persona creation.
- Conversation export.
- Improved chat interface and user experience.
- Deployment to a cloud hosting platform.
- More comprehensive automated tests.

## Disclaimer

This is an independent educational software project developed for learning and portfolio purposes. The fictional-character personas are inspired by existing fictional characters and are not official representations or endorsements.

