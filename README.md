# PARKVISION AI
Smart Parking Space Detection and Availability Monitoring Using AI (Parul University major project).

## What is inside
- `index.html` - the full website (3D campus, BMW parking cinema, BMW entry/exit gate, reservations, map and navigation, analytics, AI detection upload, users, settings). Static page, no build step.
- `satellite.html` - satellite slot mapper (Leaflet + Esri imagery). Outline bays and export `slots.json`.
- `backend/` - FastAPI + YOLO + OpenCV service (`POST /detect`).
- `database/schema.sql` - Supabase tables. `data/sample_parking.csv` - sample slots. `.env.example` - config template.

## Run locally
Open `index.html` in a browser (internet needed for three.js CDN).
Backend: `cd backend && pip install -r requirements.txt && uvicorn main:app --reload`, then set the API URL in Settings.

## Deploy
Vercel: import this repo, Framework Preset "Other", no build command, output directory root. Backend: Render/Railway. Database: Supabase.

## Important
This is a visual simulation. Slots, campus layout, BMW car, plate reading (GJ06 BM 5200), payments and the 96.4% confidence are demo values. No physical car or gate is controlled. Live occupancy needs CCTV/video or sensors plus verified slot polygons.
