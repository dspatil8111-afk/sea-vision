# 🚀 Sea Vision - Quick Start Guide

## Currently Running Services

### ✅ Frontend
- **URL**: http://localhost:5000
- **Status**: Running with hot-reload enabled
- **Command**: `npm run dev` (already running in Terminal 1)

### ✅ Backend API
- **URL**: http://127.0.0.1:8000
- **API Docs**: http://127.0.0.1:8000/docs (Swagger UI)
- **Status**: Running with auto-reload enabled
- **Command**: `python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload`

---

## 🎯 Key Features Connected

| Feature | Endpoint | Status |
|---------|----------|--------|
| 📍 Pollution Hotspots Map | `GET /api/hotspots` | ✅ Live |
| 💬 Community Reports | `POST /api/reports` | ✅ Live |
| 📊 Climate Charts | `GET /api/climate` | ✅ Live |
| 🦢 Species Migration | `GET /api/species` | ✅ Live |

---

## 📖 How to Access

### View Live Application
Open browser and go to: **http://localhost:5000**

### Navigate to Pages
1. **Home**: http://localhost:5000/
2. **Map Dashboard**: http://localhost:5000/map-dashboard
3. **Community Reports**: http://localhost:5000/community
4. **Climate Insights**: http://localhost:5000/climate
5. **Species Tracking**: http://localhost:5000/species
6. **Reports Analytics**: http://localhost:5000/reports

### View API Documentation
Open browser and go to: **http://127.0.0.1:8000/docs**

---

## 🔧 Configuration Files

### `.env` - Environment Variables
```bash
VITE_API_URL=http://127.0.0.1:8000
VITE_MAPBOX_TOKEN=your_mapbox_token_here
```

### `backend/database.py`
Database connection configuration (currently using SQLite or in-memory)

### `backend/routers/`
- `hotspots.py` - Pollution hotspot endpoints
- `climate.py` - Climate data endpoints
- `species.py` - Species migration endpoints
- `reports.py` - Community report endpoints

---

## 🧪 Test the APIs

### Using Swagger UI (Recommended)
1. Go to: http://127.0.0.1:8000/docs
2. Click on any endpoint to expand
3. Click "Try it out" button
4. Click "Execute" to test

### Using cURL

**Get Hotspots:**
```bash
curl http://127.0.0.1:8000/api/hotspots
```

**Get Climate Data:**
```bash
curl http://127.0.0.1:8000/api/climate
```

**Get Species Routes:**
```bash
curl http://127.0.0.1:8000/api/species
```

**Submit a Report:**
```bash
curl -X POST http://127.0.0.1:8000/api/reports \
  -F "name=John Doe" \
  -F "location=Ganga River" \
  -F "description=Visible pollution" \
  -F "image=@path/to/image.jpg"
```

---

## 📁 Project Structure

```
EcoSenseMonitor/
├── client/                      # React Frontend
│   ├── src/
│   │   ├── components/         # Reusable UI components
│   │   ├── pages/              # Page components
│   │   │   ├── map-dashboard.tsx
│   │   │   ├── community.tsx
│   │   │   ├── climate.tsx
│   │   │   └── species.tsx
│   │   ├── hooks/              # Custom React hooks
│   │   └── lib/                # Utilities
│   └── index.html
├── backend/                     # FastAPI Backend
│   ├── main.py                 # App entry point
│   ├── database.py             # DB connection
│   ├── models.py               # SQLAlchemy models
│   ├── routers/                # API endpoints
│   │   ├── hotspots.py
│   │   ├── climate.py
│   │   ├── species.py
│   │   └── reports.py
│   ├── data/                   # Sample GeoJSON & CSV files
│   └── requirements.txt
├── server/                      # Express server config
├── shared/                      # Shared types/schemas
├── .env                        # Environment variables
└── package.json
```

---

## 🔄 Data Flow

### Map Component Flow
```
Frontend (React)
    ↓
fetch(VITE_API_URL/api/hotspots)
    ↓
Backend (FastAPI)
    ↓
Query Database
    ↓
Return GeoJSON
    ↓
Render Markers on Map
```

### Report Submission Flow
```
User fills form
    ↓
Form Submit
    ↓
POST to /api/reports with FormData
    ↓
Backend processes & saves
    ↓
Success toast to user
```

---

## ✨ What Works

✅ Live pollution hotspots with custom markers  
✅ Community report submission with image upload  
✅ Climate trend charts with real data  
✅ Species migration animation  
✅ Error handling and user feedback  
✅ Responsive mobile design  
✅ Dark mode UI  
✅ Hot module replacement (HMR) for development  

---

## 🚨 If Something Breaks

### Frontend Issues
1. Open browser dev console (F12)
2. Check Network tab for failed API calls
3. Look for error messages in Console
4. Check if backend is running at http://127.0.0.1:8000/docs

### Backend Issues
1. Check terminal output for error messages
2. Verify database is properly configured
3. Check if tables were created
4. Restart backend server

### Connection Issues
1. Verify both servers are running
2. Check `VITE_API_URL` in `.env`
3. Check CORS configuration in `backend/main.py`
4. Try accessing `http://127.0.0.1:8000/` directly

---

## 📊 Sample Database Queries

The backend has endpoints to check data availability:

```bash
curl http://127.0.0.1:8000/api/reports/summary
```

Response:
```json
{
  "hotspots_count": 15,
  "reports_count": 5,
  "climate_records": 180,
  "species_routes": 3,
  "generated_at": "2025-11-12T19:00:00"
}
```

---

## 🎓 Learning Resources

### Frontend
- React Hooks: https://react.dev/reference/react
- React Leaflet: https://react-leaflet.js.org/
- Tailwind CSS: https://tailwindcss.com/docs

### Backend
- FastAPI Docs: https://fastapi.tiangolo.com/
- SQLAlchemy ORM: https://docs.sqlalchemy.org/

---

## 📞 Need Help?

### Check These First
1. Are both servers running?
2. Is there network connectivity?
3. Check browser console for errors
4. Check terminal output for backend errors

### Review the Code
- Frontend components: `client/src/pages/`
- Backend routers: `backend/routers/`
- API documentation: http://127.0.0.1:8000/docs

---

**Status**: ✅ All systems operational  
**Last Updated**: November 12, 2025  
**Ready for**: Development & Testing
