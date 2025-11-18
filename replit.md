# Ripple AI - Environmental Monitoring Dashboard

A comprehensive environmental monitoring dashboard for tracking India's pollution hotspots, climate data, and marine species migration patterns.

## Project Overview

Ripple AI is a full-stack React application built with:
- **Frontend**: React, TypeScript, Tailwind CSS, Shadcn UI
- **Backend**: Express.js, Node.js
- **Data Visualization**: Chart.js, Mapbox GL JS
- **State Management**: TanStack Query

## Features

### 1. Home Dashboard
- Welcome section with India map illustration
- Quick stats overview (monitoring sites, reports, water quality, species tracked)
- Feature highlights cards

### 2. Map Dashboard
- Interactive Mapbox map centered on India
- Color-coded pollution hotspot markers (High/Medium/Low severity)
- Clickable markers with detailed popup information
- Pollution trend line chart (6-month historical data)
- Key metrics: River Health Index, Plastic Waste Detection

### 3. Climate Monitoring
- Average sea temperature tracking with trend indicators
- Flood risk prediction status
- Climate insights and monitoring information

### 4. Species Migration
- Animated visualization of marine species migration paths
- Focus on turtle species (Olive Ridley, Green Sea, Leatherback)
- Interactive SVG-based path animation

### 5. Community Reporting
- Form-based pollution incident reporting
- Location and description fields
- Image upload placeholder
- Form validation with Zod schemas
- Success/error toast notifications

### 6. Reports (Coming Soon)
- Planned feature for generating environmental analysis reports
- Preview of upcoming functionality

## Setup Instructions

### Prerequisites
- Node.js 20+
- Mapbox account (free tier works)

### Environment Variables

1. Create a `.env` file in the root directory:
```bash
cp .env.example .env
```

2. Get a Mapbox access token:
   - Go to https://www.mapbox.com/
   - Create a free account
   - Navigate to "Access tokens" in your account settings
   - Copy your default public token

3. Add the token to your `.env` file:
```
VITE_MAPBOX_TOKEN=your_actual_mapbox_token_here
```

### Running the Application

```bash
npm install
npm run dev
```

The application will be available at `http://localhost:5000` (or the configured port).

## Project Structure

```
├── client/
│   ├── src/
│   │   ├── components/
│   │   │   ├── ui/           # Shadcn UI components
│   │   │   ├── app-sidebar.tsx
│   │   │   ├── map-component.tsx
│   │   │   ├── pollution-chart.tsx
│   │   │   └── stat-card.tsx
│   │   ├── pages/
│   │   │   ├── home.tsx
│   │   │   ├── map-dashboard.tsx
│   │   │   ├── climate.tsx
│   │   │   ├── species.tsx
│   │   │   ├── community.tsx
│   │   │   └── reports.tsx
│   │   ├── lib/
│   │   │   ├── static-data.ts  # Static pollution/climate data
│   │   │   └── queryClient.ts
│   │   ├── App.tsx
│   │   └── index.css          # Tailwind + custom styles
│   └── index.html
├── server/
│   ├── routes.ts              # API endpoints
│   ├── storage.ts             # In-memory data storage
│   └── index.ts
├── shared/
│   └── schema.ts              # Shared TypeScript types
└── package.json
```

## Design System

### Colors
- **Background**: Custom dark theme (#0b0f15)
- **Primary (Ripple Blue)**: #00b4d8
- **Text**: #e0e0e0 (light gray)
- **Severity Indicators**:
  - High: #ef4444 (red)
  - Medium: #fbbf24 (yellow)
  - Low: #10b981 (green)

### Typography
- Font: Poppins
- Hierarchy: text-3xl (titles), text-xl (sections), text-base (body)

### Spacing
- Consistent spacing using Tailwind units: p-4, p-6, p-8, gap-4, gap-6

## API Endpoints

### Community Reports
- `POST /api/community-reports` - Submit a new pollution report
- `GET /api/community-reports` - Fetch all reports
- `GET /api/community-reports/:id` - Fetch a single report

## Static Data

The MVP uses static data for demonstration purposes:
- 3 pollution hotspots (Ganga River, Yamuna River, Mumbai Coast)
- 6 months of pollution trend data
- Climate data (sea temperature, flood risk)
- Species migration paths

## Future Enhancements

- Real-time pollution data integration via external APIs
- User authentication and report tracking
- Actual image upload and storage for community reports
- Downloadable PDF reports with analytics
- Advanced filtering and search for pollution hotspots
- Historical data comparison and trend analysis
- Mobile app version

## Technology Stack

- **Frontend Framework**: React 18 with TypeScript
- **Routing**: Wouter (lightweight React router)
- **UI Components**: Shadcn UI (Radix UI + Tailwind CSS)
- **Forms**: React Hook Form + Zod validation
- **Data Fetching**: TanStack Query (React Query)
- **Maps**: Mapbox GL JS + react-map-gl
- **Charts**: Chart.js + react-chartjs-2
- **Styling**: Tailwind CSS with custom dark theme
- **Backend**: Express.js
- **Validation**: Zod schemas

## Contributing

This is a demonstration project showcasing environmental monitoring capabilities. For production use, integrate with real pollution monitoring APIs and databases.

## License

MIT
