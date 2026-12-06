# Study Helper Agent
A Python AI agent that reads my study notes (text and PDF) and answers questions in simple words.
## Details
Tools: read_file, list_files, read_pdf
Built with: Python, Gemini API
Model tested: gemini-3.8-flash
-test: 5 of 5 questions from my own notes answered correctly(small test)

## How to run:
1. pip install google-genai python-dotenv pypdf
2. Create a .env file with GEMINI_API_KEY=your_key
3. Run: python agent_v1.py
