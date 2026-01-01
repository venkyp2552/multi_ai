# Multi-Tool AI Application

A consolidated AI application featuring a Text Summarizer, Idea Generator, and Simple Chatbot, built with **Gradio** and **Transformers**.

## Features

1.  **Text Summarizer**: Condenses long articles or text blocks into concise summaries.
2.  **Idea Generator**: Brainstorms creative ideas based on your topics.
3.  **Simple Chatbot**: Answers questions and holds basic conversation.

## Prerequisites

-   Python 3.8 or higher installed.

## Installation

1.  Open a terminal in this directory.
2.  Install the required dependencies:

    ```bash
    pip install -r requirements.txt
    ```

    *Note: This will install `torch` and `transformers`, which may take a few minutes depending on your internet connection.*

## How to Run

1.  Run the application with the following command:

    ```bash
    python app.py
    ```

2.  Wait for the application to start. You will see a local URL (e.g., `http://127.0.0.1:7860`) in the terminal.
3.  Open that URL in your web browser.

## Architecture

-   `app.py`: The main entry point containing the Gradio UI definition.
-   `logic/`: Contains the backend logic for each tool.
    -   `summarizer.py`: Logic for summarization functionality.
    -   `generator.py`: Logic for text generation.
    -   `chatbot.py`: Logic for the conversational agent.
-   `requirements.txt`: List of Python dependencies.

## Troubleshooting

-   **First Run Slowness**: The first time you run the app, it will download necessary AI models from Hugging Face. This is normal.
-   **Missing Dependencies**: If you see import errors, ensure you ran the `pip install` command.
