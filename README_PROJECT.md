
Sea Vision — Project README


Overview

Sea Vision is a lightweight full-stack application to monitor India's coastal and inland water health. It visualizes pollution hotspots, climate metrics, and species migration routes on an interactive map and dashboard.

Primary features

- Interactive map of pollution hotspots (GeoJSON / Leaflet markers)
- Climate charts (CSV → JSON) for regional trends
- Species Migration Tracker (animated LineString routes + custom markers)
- Community reports (upload/submit) and basic static file hosting under `/uploads`

Tech stack

- Backend: Python 3, FastAPI, Uvicorn, SQLAlchemy, python-dotenv
- Frontend: React + TypeScript, Vite, Tailwind CSS, react-leaflet (Leaflet), Chart.js
- Data: GeoJSON & CSV in `backend/data/`, SQLite database at `ripple.db`

Project layout (important files)

- backend/
  - main.py — FastAPI app setup, CORS, routers
  - models.py — SQLAlchemy models: Hotspot, CommunityReport, ClimateData, SpeciesRoute
  - database.py — Engine and session setup (defaults to sqlite:///./ripple.db)
  - routers/ — API routers: hotspots, species, climate, reports
  - data/ — Source GeoJSON/CSV used to seed DB
  - requirements.txt — Python dependencies
- client/
  - src/pages/species.tsx — Species migration page (fetches `/api/species`, renders polylines)
  - src/components/map-component.tsx — Map wrapper used by pages
  - index.css / Tailwind config — styling and marker CSS (e.g., `.custom-species-marker`)
- load_data.py — script to seed DB from `backend/data/`
- README_PROJECT.md — (this file)

Key technical details and conventions

- GeoJSON coordinate order: backend data and DB store coordinates using the GeoJSON standard [longitude, latitude].
- Leaflet coordinate order: Leaflet expects [latitude, longitude]. The frontend converts GeoJSON [lon,lat] → [lat,lon] before rendering polylines or markers.
- Environment config: `.env` at project root should contain at least:
  - VITE_API_URL (e.g., http://127.0.0.1:8000)
  - ALLOWED_ORIGINS (e.g., http://localhost:5000)
  - VITE_MAPBOX_TOKEN (optional, for Mapbox tiles)

Database schema (summary from `backend/models.py`)

- Hotspot
  - id: Integer (PK)
  - name: String
  - lat: Float
  - lon: Float
  - severity: String
  - pollutant_type: String
  - detected_at: DateTime
  - confidence: Float
  - image_url: String

- ClimateData
  - id, region, date (ISO label), sea_surface_temp, rainfall_mm, flood_risk

- SpeciesRoute
  - id: Integer
  - species_name: String
  - coordinates: JSON (array of [lon, lat] pairs)
  - season: String

Running the project locally (PowerShell on Windows)

1) Backend

```powershell
# activate venv if you have one
& ".\.venv\Scripts\Activate.ps1"

# install backend deps (one time)
& ".\.venv\Scripts\pip.exe" install -r backend/requirements.txt

# seed DB (one time or when you update data files)
cd "E:\Ripple AI\Ripple Prototype_1\EcoSenseMonitor"
& "E:/Ripple AI/Ripple Prototype_1/.venv/Scripts/python.exe" load_data.py

# run backend (dev)
& "E:/Ripple AI/Ripple Prototype_1/.venv/Scripts/python.exe" -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```

2) Frontend

```powershell
cd "E:\Ripple AI\Ripple Prototype_1\EcoSenseMonitor"
npm install
npm run dev
# open the URL Vite reports (typically http://localhost:5000)
```

API endpoints (high level)

- GET /api/hotspots — returns GeoJSON FeatureCollection of hotspots
- GET /api/hotspots/{id} — returns a single Feature
- GET /api/species — returns FeatureCollection of species migration LineStrings (GeoJSON coordinates [lon,lat])
- GET /api/climate — returns climate records for charts

Important runtime notes & troubleshooting

- CORS: Make sure `ALLOWED_ORIGINS` in `.env` includes the exact frontend origin (scheme + host + port). After editing `.env`, restart the backend.
- Coordinates: If routes or markers show in unexpected locations, verify that the frontend is converting coordinates from [lon,lat] to [lat,lon] before passing them to Leaflet. See `client/src/pages/species.tsx` for the conversion.
- File encoding: Some JSON/GEOJSON editors on Windows add a BOM (Byte Order Mark). If `load_data.py` fails to parse a GeoJSON file, resave it as UTF-8 without BOM.
- Port conflicts: If uvicorn fails to bind, check which process is occupying the port:
  ```powershell
  Get-NetTCPConnection -LocalPort 8000 | Format-List *
  # then kill process with Stop-Process -Id <pid> if appropriate
  ```
- For heavy usage, migrate to Postgres + PostGIS and deploy behind a proper ASGI server.

Suggested next improvements

- Add tests for routers and the data loader
- Add server-side bounding-box filtering for hotspots (viewport-aware queries)
- Add SSE or WebSocket streaming for real-time species tracking
- Migrate to Postgres/PostGIS for spatial queries and scale

Contact & notes

If you want, I can:
- Commit these documentation files and create a short `README.md` in the repo root (done: README_PROJECT.md)
- Add quick endpoint smoke-test scripts (PowerShell)
- Add a `Makefile` or `npm` scripts for common tasks (seed, run, lint)

---

Generated on 2025-11-12 by the project assistant.
