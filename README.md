# YouTube RAG Chat

A RAG (Retrieval-Augmented Generation) application that allows you to chat with YouTube video transcripts. This application uses advanced AI to retrieve relevant parts of a video transcript and generate accurate responses to your questions.

## Features

-   **Chat with YouTube Videos**: Simply paste a YouTube URL and start asking questions about the content.
-   **RAG Architecture**: Uses Retrieval-Augmented Generation to provide context-aware answers.
-   **Multi-Provider Support**: Seamlessly switch between OpenAI, Google Gemini, and Anthropic Claude for LLM capabilities.
-   **Vector Search**: Utilizes ChromaDB for efficient similarity search of transcript segments.
-   **Dockerized**: Fully containerized application for easy deployment.
-   **Modern UI**: Clean and responsive interface built with HTML/CSS/JS.

## Project Structure

```
Youtube_Transcript/
├── app/                    # Backend application code
│   ├── api/                # API route definitions
│   ├── core/               # Configuration and core logic
│   ├── controller/         # Business logic controllers
│   ├── models/             # Pydantic models
│   ├── services/           # External service integrations (LLM, YouTube)
│   └── main.py             # FastAPI entry point
├── chroma_db/              # Persistent storage for Vector DB
├── docker-compose.yml      # Docker composition file
├── Dockerfile              # Backend Dockerfile
├── index.html              # Frontend entry point
├── script.js               # Frontend logic
├── styles.css              # Frontend styling
└── requirements.txt        # Python dependencies
```

## Prerequisites

-   Python 3.10+
-   Docker & Docker Compose (for containerized run)
-   API Keys:
    -   OpenAI API Key (if using OpenAI)
    -   HuggingFace Token (for embeddings)
    -   Google API Key (if using Google Gemini)
    -   Anthropic API Key (if using Claude)

## Setup

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd Youtube_Transcript
    ```

2.  **Environment Variables**:
    Create a `.env` file in the root directory and add your keys:
    ```env
    OPENAI_API_KEY=your_openai_key
    HF_TOKEN=your_huggingface_token
    # Optional:
    # GOOGLE_API_KEY=your_google_key
    # ANTHROPIC_API_KEY=your_anthropic_key
    ```

3.  **Configuration**:
    You can configure the models and providers in `app/core/config.py` or via environment variables:
    -   `LLM_PROVIDER`: `openai`, `google`, or `anthropic`
    -   `EMBEDDING_PROVIDER`: `openai`, `google`, or `huggingface`
    -   `IS_CHROMA_PERSISTENT`: `True` or `False`

## Running with Docker (Recommended)

1.  **Build and Start**:
    ```bash
    docker-compose up --build
    ```

2.  **Access**:
    -   Frontend: `http://localhost:3000`
    -   Backend API: `http://localhost:8001`
    -   API Docs: `http://localhost:8001/docs`

## Running Locally (Manual)

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Start the Backend**:
    ```bash
    uvicorn app.main:app --reload --port 8001
    ```

3.  **Start the Frontend**:
    ```bash
    python3 -m http.server 3000
    ```
    Then open `http://localhost:3000`.

## Usage

1.  **Initialize Knowledge Base**:
    -   Enter a YouTube URL in the input field.
    -   Click "Initialize Knowledge Base".
    -   The system will download the transcript, chunk it, and store embeddings in ChromaDB.

2.  **Chat**:
    -   Once initialized, type your question in the chat box.
    -   Click "Send" to get an answer based on the video content.

### API Documentation

The backend exposes the following REST endpoints:

#### Initialize Chat
-   **URL**: `/api/v1/init`
-   **Method**: `POST`
-   **Body**:
    ```json
    {
      "url": "https://www.youtube.com/watch?v=..."
    }
    ```
-   **Description**: Downloads transcript and initializes the vector store.

#### Send Message
-   **URL**: `/api/v1/message`
-   **Method**: `POST`
-   **Body**:
    ```json
    {
      "message": "What is this video about?"
    }
    ```
-   **Description**: Sends a user query to the RAG pipeline and returns the generated response.

## Troubleshooting

-   **Docker Port Conflicts**: If port 8001 or 3000 is in use, modify the `ports` mapping in `docker-compose.yml`.
-   **API Key Errors**: Ensure your `.env` file is correctly formatted and keys are valid.
-   **YouTube Transcript Issues**: Some videos may not have transcripts available. The application requires videos with closed captions/transcripts.
-   **Connection Refused**: If the frontend cannot talk to the backend, check if the `API_BASE_URL` in `script.js` matches your backend URL (default: `http://localhost:8001/api/v1`).
