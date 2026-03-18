# Rule-Based Chatbot Application

A full-stack, rule-based chatbot demonstrating Natural Language Processing (NLP) techniques like keyword extraction and regex pattern matching. It handles 15+ intents, contains fallback logic, and serves a modern responsive UI using Vanilla web technologies and FastAPI.

## Technologies Used
- **Backend:** Python, FastAPI, Regex `re`, Uvicorn
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (Fetch API)
- **Concepts:** Natural Language Processing, Pattern Matching, Rule-based Dialogue Systems

## Project Structure
```text
rule_based_chatbot/
├── backend/
│   ├── main.py            # FastAPI Application
│   ├── chatbot.py         # Bot Logic with Regex Intents
│   └── requirements.txt   # Python Dependencies
├── frontend/
│   ├── index.html         # Chat UI
│   ├── style.css          # Modern dark/light UI Styling
│   └── app.js             # API Request Logic
├── README.md              # Project Setup
└── analysis.md            # Analysis: Rule-Based vs Neural Systems
```

## Setup Instructions

### 1. Backend Setup
Ensure you have Python 3.8+ installed.

1. Navigate to the `backend` directory:
   ```bash
   cd backend
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the FastAPI server:
   ```bash
   python main.py
   ```
   *The server will start at http://localhost:8000.*

### 2. Frontend Setup
Because the frontend uses Vanilla HTML/JS, you don't need a heavy build process.

1. Open `frontend/index.html` directly in any web browser.
2. Ensure your backend server is running so the frontend can successfully communicate over `localhost:8000/api/chat`.

## How It Works
The chatbot uses simple rule-based logic to process inputs:
1. User input is lowercased and passed into the `RuleBasedChatbot.get_response()` function.
2. The bot iterates through 15+ predefined intents (Greeting, Joke, Weather, etc.).
3. Regular Expressions (Regex) are used to match keywords or phrases from the user's input.
4. Entity extraction is performed on specific intents (e.g., "My name is [Name]").
5. If a match occurs, a corresponding response is returned. If not, fallback logic is triggered.

## Next Steps
This project serves as a foundational approach to conversation logic. For serious production environments, exploring transformer-based dialogue systems like BERT or GPT architectures is highly recommended. Read `analysis.md` for a deeper dive into the limitations of rule-based systems.
