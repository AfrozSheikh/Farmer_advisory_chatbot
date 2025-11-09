# Farmer Advisory Chatbot - Project Overview

## Project Description

The Farmer Advisory Chatbot is a web-based AI-powered application designed to assist farmers with agricultural queries. It provides expert advice on various farming topics including crops, soil management, fertilizers, pesticides, irrigation, weather effects, farming techniques, livestock, and market rates. The chatbot ensures responses are tailored for farmers, keeping them simple, actionable, and easy to understand.

## Key Features

- **User Authentication**: Secure registration and login system for personalized experiences.
- **AI-Powered Responses**: Utilizes Google Gemini AI for intelligent, context-aware farming advice.
- **Conversation Threads**: Users can maintain multiple conversation threads, allowing them to revisit and continue previous discussions.
- **Real-time Streaming**: Responses are streamed in real-time for a smooth user experience.
- **Persistent Storage**: All conversations are saved in a SQLite database, ensuring data persistence across sessions.
- **Responsive Web Interface**: Clean, user-friendly interface built with HTML, CSS, and JavaScript.
- **Session Management**: Secure session handling with Flask-Login for user-specific data isolation.

## Tech Stack

### Backend
- **Python**: Core programming language
- **Flask**: Web framework for building the application
- **SQLite**: Database for user management and chat persistence
- **LangChain**: Framework for building AI applications
- **LangGraph**: Library for creating stateful, multi-actor applications with LLMs
- **Google Gemini AI**: Large language model for generating farming advice

### Frontend
- **HTML5**: Markup for web pages
- **CSS3**: Styling for responsive design
- **JavaScript**: Client-side interactivity and AJAX for real-time chat

### Libraries and Tools
- **Flask-Login**: User session management
- **Werkzeug**: Password hashing and security
- **python-dotenv**: Environment variable management


## How It Works

### Architecture Overview

The application follows a modular architecture with clear separation of concerns:

1. **Application Entry Point (`app.py`)**: Initializes the Flask app, sets up blueprints, and configures authentication.

2. **Authentication Module (`auth.py`)**: Handles user registration, login, and logout. Uses Flask-Login for session management.

3. **Farmer Chat Module (`farmer.py`)**: Manages chat routes, thread switching, and message handling. Integrates with the backend AI system.

4. **AI Backend (`backend.py`)**: Contains the core chatbot logic using LangGraph. Defines the chat state, nodes, and graph compilation. Uses Google Gemini for AI responses.

5. **Data Models (`models.py`)**: Defines the User model and handles database initialization for user data.

6. **Utilities (`utilities.py`)**: Provides helper functions for thread ID generation and session management.

### Chat Flow

1. **User Interaction**: Users interact through the web interface, sending messages via AJAX requests.

2. **Message Processing**: The `farmer_chat` route in `farmer.py` receives the message and passes it to the LangGraph chatbot.

3. **AI Response Generation**:
   - The chatbot maintains conversation state using LangGraph's checkpointing system.
   - A system message defines the AI's role as a farming assistant.
   - The Google Gemini model generates responses based on the conversation history.
   - Responses are filtered to ensure they relate to farming topics.

4. **Response Streaming**: The AI response is streamed back to the client in real-time using Server-Sent Events.

5. **Persistence**: All messages are stored in the SQLite database using LangGraph's SqliteSaver for thread persistence.

### User Session Management

- Each user has a unique ID, and chat threads are prefixed with the user ID for isolation.
- Session data includes the current thread ID and message history for quick access.
- Users can switch between threads, and the system loads the appropriate conversation history.

### Security Considerations

- Passwords are hashed using Werkzeug's security functions.
- User sessions are managed securely with Flask-Login.
- API keys and sensitive data are stored in environment variables.
- Input validation is performed on user inputs to prevent injection attacks.

## Important Notes

- The chatbot is specifically trained to respond only to farming-related queries. Off-topic questions receive a predefined response directing users back to farming topics.
- The application uses SQLite for simplicity and ease of deployment, but can be scaled to more robust databases if needed.
- The AI model (Google Gemini) requires an API key and may have usage limits based on your Google Cloud account.
- The application is designed to run in debug mode for development. For production deployment, additional security measures and optimizations should be implemented.
- Conversation threads are user-specific, ensuring privacy and personalized experiences.
- The frontend uses vanilla JavaScript for simplicity, but could be enhanced with modern frameworks like React for more complex interactions.

## Future Enhancements

Potential areas for expansion include:
- Integration with weather APIs for real-time farming advice
- Image recognition for crop disease identification
- Multi-language support for diverse farmer communities
- Integration with agricultural databases for market prices and trends
- Mobile app development for on-the-go access
- Voice input/output capabilities for accessibility

This project demonstrates the power of combining web development frameworks with modern AI technologies to create practical, domain-specific applications that can make a real difference in people's lives.
