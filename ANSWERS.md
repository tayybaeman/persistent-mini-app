
## 1. How to run

Install dependencies:
pip install fastapi uvicorn sqlalchemy openai

Run project:
cd backend
uvicorn main:app --reload

Open:
http://127.0.0.1:8000/docs

## 2. Stack choice

I chose FastAPI, SQLite, and Python because they are lightweight, easy to use, and fast to develop with.

FastAPI makes API development simple and automatic documentation is very helpful.

SQLite was chosen because it stores data in a local file and does not require complex setup.

A worse choice would have been Django or a full PostgreSQL setup because it would be overkill for this small project and slower to develop.


## 3. One real edge case

Handled case: deleting a note that does not exist.

File: backend/main.py (delete API)

If the note ID is not found, the function will not crash because we check before deleting.

Without this check, the app would throw an error and crash the request.


## 4. AI usage

I used ChatGPT to help design the FastAPI structure and to generate the AI summarization feature using OpenAI API.

I asked for:
- CRUD API structure
- database setup
- AI summarization endpoint

I modified the AI-generated code by simplifying it and removing unnecessary complexity so that it is easier to understand and maintain.


## 5. Honest gap

One limitation of my project is that it does not have a frontend UI.

Currently, it only works via FastAPI Swagger UI.

If I had more time, I would build a React frontend to make it more user-friendly and visually interactive.