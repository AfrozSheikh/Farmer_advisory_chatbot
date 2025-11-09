# Farmer Advisory Chatbot

A web-based chatbot application designed to provide farming-related advice using AI.

## Prerequisites

- Python 3.8 or higher
- A Google Gemini API key (obtain from [Google AI Studio](https://makersuite.google.com/app/apikey))

## Setup Instructions

### 1. Clone or Download the Project

Ensure you have the project files in your working directory.

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate the virtual environment:

- On Windows:
  ```bash
  venv\Scripts\activate
  ```

- On macOS/Linux:
  ```bash
  source venv/bin/activate
  ```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

1. Copy the `sample_env` file to `.env`:
   ```bash
   cp sample_env .env
   ```

2. Edit the `.env` file and replace the placeholder with your actual Google Gemini API key:
   ```
   GEMINI_API_KEY=your_actual_gemini_api_key_here
   ```

   Optional: You can also set other environment variables if needed (e.g., `FLASK_SECRET_KEY`, `CHAT_DB`).

### 5. Run the Application

```bash
python app.py
```

The application will start in debug mode and be accessible at `http://localhost:5000`.

## Usage

1. Open your web browser and navigate to `http://localhost:5000`.
2. Register a new account or log in with existing credentials.
3. Start chatting with the AI assistant about farming-related topics.
4. Your conversations are saved in threads for easy access later.

## Additional Commands

- To deactivate the virtual environment:
  ```bash
  deactivate
  ```

- To run the application on a different port (e.g., 8000):
  ```bash
  FLASK_RUN_PORT=8000 python app.py
  ```

- To run without debug mode:
  ```bash
  FLASK_DEBUG=0 python app.py
  ```

## Troubleshooting

- If you encounter issues with the Gemini API, ensure your API key is valid and has sufficient quota.
- Check that all dependencies are installed correctly by running `pip list`.
- Ensure the SQLite databases (`users.db` and `chatbot.db`) are writable.

## Project Structure

- `app.py`: Main Flask application entry point
- `auth.py`: Authentication routes (login, register, logout)
- `farmer.py`: Farmer chat routes and logic
- `backend.py`: AI chatbot backend using LangChain and LangGraph
- `models.py`: User model and database initialization
- `utilities.py`: Helper functions for thread management
- `templates/`: HTML templates for the web interface
- `static/`: CSS and JavaScript files
- `requirements.txt`: Python dependencies
- `sample_env`: Sample environment variables file
