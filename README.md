# KrishiMitra AI

Climate-smart farmer decision support MVP. It combines crop observations, demo weather and a provider-based AI analysis into simple, safety-first guidance. The initial UI supports English, Hindi and Telugu.

## Architecture

- `src/` — React + TypeScript, mobile-first application.
- `backend/app/` — FastAPI API, schemas, crop-vision/weather/translation/speech provider interfaces, mock providers and a weather-risk engine.
- MongoDB is configured through environment variables for the next persistence step; demo mode works without it.

## Run locally

Copy `.env.example` to `.env`. Start the API:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

In a second terminal:

```powershell
npm install
npm run dev
```

Open the URL shown by Vite (normally `http://localhost:5173`). The Vite proxy sends `/api` calls to FastAPI.

## Providers and production setup

`MockAIProvider` and `MockWeatherProvider` deliberately return `mode: demo`; the UI labels all resulting weather and analysis data as demo. Replace those classes with real provider implementations using the interfaces in `backend/app/providers.py`, selected from server-side environment variables. Never put API keys in the React app.

For MongoDB, set `MONGODB_URL` and `MONGODB_DATABASE`, then add repositories behind the API service layer. Keep farmer photos in a private storage provider and store only their protected references in MongoDB.

## Deploying

Deploy the React client to Vercel using `npm run build`. Deploy FastAPI to a Python-capable service (Render, Railway, Fly.io, etc.), set the Vercel `VITE_API_URL` / proxy configuration for that API, and configure CORS with the production frontend origin. Add all secrets in each host's environment settings.
