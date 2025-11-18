# Ripple AI - Environmental Monitoring Dashboard Design Guidelines

## Design Approach
**System**: Custom dark theme environmental monitoring dashboard with data visualization focus
**Aesthetic**: Modern, professional data-centric interface with clean lines and sophisticated color treatment

## Core Design Elements

### Typography
- **Font Family**: Poppins (all weights via Google Fonts CDN)
- **Hierarchy**:
  - Page titles: text-2xl to text-3xl, font-semibold
  - Section headers: text-xl, font-medium
  - Card titles: text-lg, font-medium
  - Body text: text-base, font-normal
  - Chart labels: text-sm

### Color Palette
- **Background**: #0b0f15 (deep dark blue-black)
- **Text**: #e0e0e0 (light gray, high contrast)
- **Accent/Primary**: #00b4d8 (Ripple Blue - vibrant cyan)
- **Severity Indicators**:
  - High: Red markers (#ef4444)
  - Medium: Yellow markers (#fbbf24)
  - Low: Green markers (#10b981)

### Layout System
- **Spacing**: Tailwind units of 4, 6, 8 for consistent rhythm (p-4, p-6, p-8, gap-4, gap-6)
- **Container**: Max-width content areas with appropriate padding
- **Grid**: Use CSS Grid for dashboard cards (grid-cols-1 md:grid-cols-2 lg:grid-cols-3)

## Component Library

### Navigation
**Sidebar**:
- Fixed left sidebar on desktop, collapsible hamburger menu on mobile
- Icon + text navigation items: Home, Map, Climate, Species, Community, Reports
- Use Heroicons for navigation icons (map-pin, home, cloud, beaker, users, document-text)
- Active state: Ripple Blue accent border or background highlight
- Smooth collapse animation with transition-all

**Top Bar**:
- Dark background with subtle border-bottom
- Logo/branding on left
- User profile or settings icon on right

### Cards & Containers
- **Styling**: rounded-2xl, shadow-lg for depth
- **Background**: Slightly lighter than main background (#141923 approximately)
- **Hover**: Subtle scale transform (hover:scale-105) with transition-transform
- **Padding**: p-6 for standard cards

### Interactive Map
- **Map Container**: Full-width section, minimum height h-96 on desktop
- **Markers**: Custom colored circles with pulse animation on hover
- **Popups**: Dark themed with white text, showing region name + severity badge
- **Controls**: Zoom controls positioned top-right

### Data Visualization
**Line Chart (Pollution Trend)**:
- Chart.js implementation with dark theme configuration
- Gridlines: Semi-transparent (#e0e0e020)
- Line color: Ripple Blue (#00b4d8)
- Fill gradient: Blue to transparent
- Responsive container with aspect ratio preservation

**Dashboard Cards**:
- Two-column grid layout (responsive to single column on mobile)
- Large numeric value (text-4xl, font-bold, text-#00b4d8)
- Descriptive label below (text-sm, text-gray-400)
- Icon in top-right corner

### Forms (Community Reporting)
- **Input Fields**: Dark background (#1f2937), light text, Ripple Blue focus ring
- **Text Area**: Minimum 4 rows for pollution description
- **File Upload**: Custom styled button with "Upload Image" placeholder
- **Submit Button**: Ripple Blue background, white text, hover:brightness-110

### Species Migration Map
- Static map placeholder showing turtle migration paths as curved lines
- Use dotted or dashed lines with arrow indicators
- Legend showing species types

### Climate Cards
- Side-by-side cards showing:
  - Average Sea Temperature (with thermometer icon)
  - Flood Prediction Status (with water droplet icon)
- Numerical data prominent, trend indicators (up/down arrows)

## Animations
- **Page Load**: Fade-in animation (animate-fade-in) on map and chart components
- **Card Hover**: Subtle lift effect (hover:shadow-2xl, hover:-translate-y-1)
- **Sidebar Toggle**: Smooth slide transition (transition-transform duration-300)
- **Map Markers**: Gentle pulse effect on high-severity markers

## Page-Specific Layouts

**Home Page**:
- Welcome section with Ripple AI branding
- India map illustration (decorative SVG or image)
- Quick stats overview (3-4 key metrics in grid)

**Map Dashboard (Main)**:
- Full-width interactive map at top (60% viewport height)
- Below map: Line chart spanning full width
- Bottom row: Two metric cards side-by-side

**Climate Page**:
- Two-card layout for sea temperature and flood prediction
- Additional chart showing climate trends over time

**Species Page**:
- Migration path map as primary content
- Legend and species information cards below

**Community Page**:
- Centered form container (max-w-2xl)
- Clear field labels, helper text for each input
- Success/error message area at top

**Reports Page**:
- Placeholder with "Generate Report" button (disabled state)
- Coming soon messaging

## Icons
- **Library**: Heroicons (CDN)
- **Usage**: 20px (h-5 w-5) for sidebar navigation, 24px (h-6 w-6) for cards

## Accessibility
- Maintain WCAG AA contrast ratios with light text on dark background
- Focus states: 2px Ripple Blue ring on all interactive elements
- Aria labels for map markers and chart data points
- Keyboard navigation support for sidebar menu

## Images
No hero images required - this is a dashboard/data application focused on maps and charts as primary visual elements.