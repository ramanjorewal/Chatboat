# Private RAG Chatbot

A private chatbot that answers questions by retrieving information from local documents and searching the live web. The application uses a lightweight TinyLlama model for local inference.

## Model Information

**Previous Model**: Gemma 3n (4B parameters) - Required significant RAM
**Current Model**: TinyLlama-1.1B-Chat-v1.0 (1.1B parameters) - Lightweight and efficient

### Why TinyLlama?

- **Smaller Size**: Only 1.1B parameters vs 4B for Gemma 3n
- **Lower Memory Usage**: Requires significantly less RAM
- 

## Features

1. **Local Document RAG**: Ingests and queries local text documents
2. **Web Search Integration**: Searches the web when local documents don't have answers
3. **Private Operation**: All processing happens locally on your device
4. **Cloud Logging**: Conversation logs stored securely in AWS Dynamodb
5. **Modern UI**: PyQt6-based user interface
6. **System Notifications**: Desktop notifications when answers are ready

## Quick Start

### Simple Two-Step Process

```bash
# Step 1: Start the backend (in one terminal)
python backend_server.py

# Step 2: Start the UI (in another terminal)
python ui.py
```

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up your `.env` file with required API keys :
   ```
   
AWS_ACCESS_KEY_ID=your_aws_access_key_id
AWS_SECRET_ACCESS_KEY=your_aws_secret_access_key
AWS_REGION=us-east-1
DYNAMODB_TABLE=your_dynamodb_table_name
GOOGLE_API_KEY=your_google_api_key
GOOGLE_CSE_ID=your_custom_search_engine_id


HUGGINGFACE_TOKEN=your_huggingface_token

RAG_CONFIDENCE_THRESHOLD=0.75

   ```





### Local Documents

Add your documents to the `docs/` folder:
- Documents are automatically processed and indexed
- Vector embeddings are cached for faster retrieval






**Note**: This is a private RAG chatbot designed for local document processing with optional web search capabilities. All data processing happens on your device for maximum privacy.

