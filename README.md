# WALL-E 🤖 Chatbot

WALL-E is a web-based AI chatbot built with **Streamlit** and **Google Gemini AI**, allowing you to interact with a generative AI in real-time. The app features a retro-themed interface and maintains chat history for an engaging user experience.

---

## Features

- Real-time chat with Google Gemini AI.
- Streaming responses for more natural conversation.
- Chat history display.
- Retro-themed background interface.
- Easy setup using `.env` for API keys.

---

## Demo

![Demo Screenshot](demo_screenshot.png)  
*(Replace with your actual screenshot)*

---

## Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/wall-e-chatbot.git
cd wall-e-chatbot
2. Create a Virtual Environment
bash
Copy code
python -m venv .venv
3. Activate the Virtual Environment
Windows:

bash
Copy code
.venv\Scripts\activate
Mac/Linux:

bash
Copy code
source .venv/bin/activate
4. Install Dependencies
bash
Copy code
pip install -r requirements.txt
5. Set Up API Key
Create a .env file in the project root:

bash
Copy code
touch .env
Add your Google API key:

ini
Copy code
GOOGLE_API_KEY=your_api_key_here
6. Run the App
bash
Copy code
streamlit run main.py
Project Structure
bash
Copy code
wall-e-chatbot/
│
├── main.py                # Streamlit app
├── requirements.txt       # Python dependencies
├── .env                   # API key configuration
├── retro_sunset_grid.png  # Background image
└── README.md              # Project documentation
Dependencies
streamlit

python-dotenv

google-generativeai

All dependencies are listed in requirements.txt for easy installation.

Usage
Type your question in the input box.

Click Ask to send the message.

The bot will stream its response in real-time.

Scroll through the chat history to review previous messages.

License
This project is open-source and available under the MIT License.