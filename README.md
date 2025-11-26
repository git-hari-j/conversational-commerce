# Conversational Web Shopper

This project is a production-ready, full-stack "Conversational Web Shopper" application. It features a 3-panel conversational shopping assistant that allows users to find and purchase products through a chat interface.

## High-Level System Architecture

The application is built with a modern, decoupled architecture, consisting of a React frontend and a Python FastAPI backend.

*   **Frontend**: A responsive React application built with Vite, styled with Tailwind CSS, and using Zustand for state management. It provides a three-panel layout for the chat interface, product results, and shopping cart.
*   **Backend**: A robust Python backend built with FastAPI. It exposes a RESTful API for the frontend to consume.
*   **AI/LLM**: The core of the backend is a series of LangGraph agents powered by Azure OpenAI. These agents are responsible for understanding user queries, searching the web, scraping product information, and ranking the results.
*   **Web Scraping**: A hybrid web scraping module that uses both `requests` and Playwright to handle static and dynamic websites.

## ASCII Architecture Diagram

```
+------------------------------------------------------------------------------------------------+
|                                        User Interface                                          |
|  +---------------------------+-------------------------------+-------------------------------+  |
|  |       Chat Panel          |      Product Grid Panel       |          Cart Panel           |  |
|  | (React, Zustand)          |      (React, Zustand)         |       (React, Zustand)        |  |
|  +---------------------------+-------------------------------+-------------------------------+  |
|                                                                                                |
+-------------------------------------------+----------------------------------------------------+
                                            |
                                            | (HTTP API Calls)
                                            |
+-------------------------------------------+----------------------------------------------------+
|                                      Backend (FastAPI)                                         |
|  +-------------------------------------------------------------------------------------------+  |
|  |                                       API Endpoints                                       |  |
|  | (/chat, /cart/add, /cart/view)                                                            |  |
|  +-------------------------------------------+-----------------------------------------------+  |
|                                            |                                                   |
|                                            | (Triggers LangGraph Workflow)                     |
|                                            |                                                   |
|  +-----------------------------------------v-------------------------------------------------+  |
|  |                             LangGraph Chat Orchestrator                                   |  |
|  |  +------------------+      +-----------------+      +----------------+      +------------+  |  |
|  |  | QueryRewriter    +----->| WebSearch       +----->| WebScraper     +----->| Product    |  |  |
|  |  | Agent (LLM)      |      | Agent           |      | Agent          |      | Extractor  |  |  |
|  |  +------------------+      +-----------------+      +----------------+      +-----+------+  |  |
|  |                                                                                   |         |  |
|  |                                                                                   |         |  |
|  |  +------------------+                                                              v         |  |
|  |  | Ranking          |<------------------------------------------------------------+         |  |
|  |  | Agent (LLM)      |                                                                        |  |
|  |  +------------------+                                                                        |  |
|  +-------------------------------------------------------------------------------------------+  |
|                                                                                                |
+------------------------------------------------------------------------------------------------+
```

## Folder Structure

### Backend

```
backend/
├── app/
│   ├── api/
│   │   ├── __init__.py
│   │   └── routers/
│   │       ├── __init__.py
│   │       ├── chat.py
│   │       └── cart.py
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── orchestrator.py
│   │   ├── product_extractor.py
│   │   ├── query_rewriter.py
│   │   ├── ranking.py
│   │   ├── web_search.py
│   │   └── web_scraper.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   └── llm_client.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── cart_manager.py
│   │   └── product_extractor.py
│   ├── utils/
│   │   ├── __init__.py
│   │   └── scraper.py
│   ├── __init__.py
│   └── main.py
├── tests/
│   ├── __init__.py
│   └── test_main.py
├── .env.example
├── .gitignore
├── requirements.txt
└── venv/
```

### Frontend

```
frontend/
├── public/
│   └── vite.svg
├── src/
│   ├── assets/
│   │   └── react.svg
│   ├── components/
│   │   ├── CartPanel.jsx
│   │   ├── ChatWindow.jsx
│   │   ├── MessageBubble.jsx
│   │   ├── PanelLayout.jsx
│   │   ├── ProductCard.jsx
│   │   └── ProductGrid.jsx
│   ├── services/
│   │   └── api.js
│   ├── store/
│   │   └── useStore.js
│   ├── App.jsx
│   ├── index.css
│   └── main.jsx
├── .gitignore
├── index.html
├── package.json
├── postcss.config.js
├── tailwind.config.js
└── vite.config.js
```

## Run Instructions

### Backend

1.  **Navigate to the backend directory:**
    ```bash
    cd backend
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Install Playwright browsers:**
    ```bash
    playwright install
    ```

5.  **Set up your environment variables:**
    *   Copy the `.env.example` file to a new file named `.env`.
    *   Fill in your Azure OpenAI credentials in the `.env` file.

6.  **Run the FastAPI server:**
    ```bash
    uvicorn app.main:app --reload
    ```
    The backend will be running at `http://localhost:8000`.

### Frontend

1.  **Navigate to the frontend directory:**
    ```bash
    cd frontend
    ```

2.  **Install the required dependencies:**
    ```bash
    npm install
    ```

3.  **Set up your environment variables:**
    *   Create a `.env` file in the `frontend` directory.
    *   Add the following line to the `.env` file:
        ```
        VITE_API_BASE_URL=http://localhost:8000/api
        ```

4.  **Run the development server:**
    ```bash
    npm run dev
    ```
    The frontend will be running at `http://localhost:5173`.

## Environment Variables

### Backend

The backend requires the following environment variables to be set for the Azure OpenAI integration:

*   `AZURE_OPENAI_API_KEY`: Your Azure OpenAI API key.
*   `AZURE_OPENAI_ENDPOINT`: Your Azure OpenAI endpoint.
*   `AZURE_OPENAI_DEPLOYMENT`: Your Azure OpenAI deployment name.

You can set these variables in a `.env` file in the `backend` directory. An example file, `.env.example`, is provided for your convenience.

### Frontend

The frontend requires the following environment variable to be set:

*   `VITE_API_BASE_URL`: The base URL for the backend API.

You can set this variable in a `.env` file in the `frontend` directory.

## API Endpoints

### Chat

*   **POST** `/api/chat`

    This endpoint is the main entry point for the conversational shopping assistant. It takes a user's query as input and returns a list of ranked products.

    **Example Request:**

    ```bash
    curl -X POST "http://localhost:8000/api/chat" \
         -H "Content-Type: application/json" \
         -d '{"query": "I am looking for a new laptop for programming"}'
    ```

## Example Conversation Flow

1.  **User:** "I'm looking for a new laptop for programming."
2.  **System (ChatOrchestrator):**
    *   **QueryRewriter:** "best laptop for programming"
    *   **WebSearch:** Searches the web for "best laptop for programming" and returns a list of URLs.
    *   **WebScraper:** Scrapes the content of each URL.
    *   **ProductExtractor:** Extracts product information (title, price, image, etc.) from the scraped HTML.
    *   **RankingAgent:** Ranks the extracted products based on the original query.
3.  **System (API Response):** Returns a list of ranked products to the frontend.
4.  **Frontend:**
    *   Displays the product results in the `ProductGrid` panel.
    *   The user can click on a product to see more details in the `CartPanel`.
    *   The user can add the product to the cart.
