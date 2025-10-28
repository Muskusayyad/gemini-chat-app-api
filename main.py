from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import shutil
import os
from typing import List
from chatbot import API_KEY
from google import genai

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_FOLDER = "uploaded_files"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    file_location = os.path.join(UPLOAD_FOLDER, file.filename)
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return JSONResponse({"fileUrl": file_location})

class ChatRequest(BaseModel):
    message: str
    attachments: List[str] = []

@app.post("/chat")
async def chat_api(req: ChatRequest):
    client = genai.Client(api_key=API_KEY)
    model = "gemini-2.5-flash"  # Or your desired model

    # Prompt and file handles as Gemini expects: [prompt, File, File, ...]
    contents = [req.message]

    for file_path in req.attachments:
        with open(file_path, "rb") as f:
            gemini_file = client.files.upload(
                file=f,
                config={"mime_type": "application/pdf"}
            )
            contents.append(gemini_file)

    response = client.models.generate_content(
        model=model,
        contents=contents
    )
    return {"response": response.text}
