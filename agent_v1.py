import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pypdf import PdfReader

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def read_file(filename: str) -> str:
    """Reads a text file and returns what is inside it."""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"Error: the file {filename} does not exist."

def list_files() -> str:
    """Lists all the files in the current folder."""
    return ", ".join(os.listdir("."))

def read_pdf(filename: str) -> str:
    """Reads a PDF file and returns its text."""
    try:
        reader = PdfReader(filename)
        text = ""
        for page in reader.pages[:10]:
            text += page.extract_text() or ""
        return text
    except FileNotFoundError:
        return f"Error: the file {filename} does not exist."

chat = client.chats.create(
    model="gemini-3.8-flash",
    config=types.GenerateContentConfig(
        tools=[read_file, list_files, read_pdf],
        system_instruction="You are a study helper for a college student. Use very simple words. Do only what the student asks. If they ask for questions, give only questions and no answers. Say which file your information came from.",
        )
    )

print("Study Helper ready. Type 'exit' to stop.")
while True:
    question = input("You: ")
    if question.lower() == "exit":
        break
    response = chat.send_message(question)
    print("Helper:", response.text)