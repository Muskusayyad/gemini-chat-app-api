# Gemini PDF Chat API Backend

A robust FastAPI backend for document-aware conversational AI using Google Gemini, supporting chat over uploaded PDFs and scalable REST endpoints for modern multimodal AI apps.

---

## 🚀 Features

- **Natural language chat with Gemini**: Summarize, answer, and analyze uploaded PDF files in natural conversations.
- **Secure file upload**: Efficient, extensible Python/FastAPI upload endpoint.
- **Seamless Gemini integration**: Uses the official `google-genai` SDK for premium multimodal intelligence.
- **CORS and proxy ready**: Designed for local or deployed use with any frontend.

---

## 🛠️ Setup & Installation

### 1. Clone the Repo

```
git clone https://github.com/Muskusayyad/gemini-chat-app-api.git
cd gemini-chat-app-api
```


### 2. Environment Variables

Create a `.env` file in the root:

```
GEMINI_API_KEY=your-gemini-api-key-here
```


### 3. Install Dependencies

```
python -m venv venv
source venv/bin/activate # On Windows: venv\Scripts\activate
pip install fastapi uvicorn python-dotenv google-genai
```


### 4. Run the API server

```
uvicorn main:app --reload --port 8000
```


The API now serves:

- `/upload` for PDF uploads (multipart/form-data)
- `/chat` for Gemini-powered responses

---

## 📦 Endpoints

| Endpoint    | Method | Description                  |
|-------------|--------|-----------------------------|
| `/upload`   | POST   | Upload PDF file (for analysis)    |
| `/chat`     | POST   | Get Gemini chat reply (with optional PDFs)   |

---

## 🤝 Author

**Muskan Sayyad**  
[LinkedIn: muskan-sayyad2002](https://www.linkedin.com/in/muskan-sayyad2002/)

---

