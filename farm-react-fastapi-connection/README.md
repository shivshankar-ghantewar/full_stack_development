# FARM Stack To-Do: React + FastAPI Connection

A beginner-friendly starter project demonstrating a React frontend calling a FastAPI backend. MongoDB is not connected yet.

## Requirements

- Python 3.10+
- Node.js and npm

## 1. Start the FastAPI backend

Open a terminal in the project folder:

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies and start the API:

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Backend: http://127.0.0.1:8000  
API documentation: http://127.0.0.1:8000/docs

## 2. Start the React frontend

Open a second terminal in the project folder:

```bash
cd frontend
npm install
npm run dev
```

Open the URL printed by Vite, usually http://localhost:5173.

## API endpoints

- `GET /` returns a connection message.
- `GET /tasks` returns two sample tasks.

The backend CORS configuration allows the Vite development origins `localhost:5173` and `127.0.0.1:5173`.

## Troubleshooting

- Keep both backend and frontend terminals running.
- If React cannot connect, check that FastAPI is running at `http://127.0.0.1:8000`.
- If you use a different frontend port, add that origin to `allow_origins` in `backend/main.py`.
