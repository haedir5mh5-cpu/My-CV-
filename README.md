# Reservoir Petrophysics Web Application

A comprehensive, interactive web application for reservoir petrophysics calculations with real-time data analysis and visualization.

## Features

✓ **Dashboard** - Key performance indicators and depth charts  
✓ **Porosity Calculations** - Density, Neutron, and Sonic methods  
✓ **Saturation Analysis** - Archie equation for water saturation  
✓ **Permeability Estimation** - Timur correlation  
✓ **Lithology Classification** - Density-Neutron crossplot analysis  
✓ **Data Management** - CRUD operations for well data  
✓ **Interactive Charts** - Real-time visualization with Chart.js  
✓ **Arabic/RTL Support** - Full right-to-left language support  

## How to Run

### Option 1: Using Python (Recommended)

1. **Navigate to the project folder:**
   ```
   cd "c:\Users\DELL\OneDrive\Desktop\بايثون\PROJECT A1\A1"
   ```

2. **Start the server:**
   ```
   python server.py
   ```

3. **Open in browser:**
   - Click the link from the terminal output, or
   - Go to: `http://localhost:8000`

4. **Stop the server:**
   - Press `Ctrl+C` in the terminal

### Option 2: Open Directly in Browser

Simply double-click `index.html` to open it in your default browser.

## Application Menu

- **لوحة التحكم (Dashboard)** - Main overview with KPIs and charts
- **المسامية (Porosity)** - Calculate porosity using multiple methods
- **الإشباع (Saturation)** - Calculate water saturation using Archie's equation
- **النفاذية (Permeability)** - Estimate permeability using Timur correlation
- **الليثولوجيا (Lithology)** - Identify rock type classification
- **إدارة البيانات (Crud)** - Manage and store well data

## System Requirements

- Modern web browser (Chrome, Firefox, Edge, Safari)
- Python 3.x (for using the server option)
- No additional packages required

## Project Structure

```
A1/
├── index.html          # Main application file
├── server.py           # Python web server
└── README.md           # This file
```

## Technical Stack

- **HTML5** - Application structure
- **CSS3** - Responsive design with RTL support
- **JavaScript** - Core calculations and interactivity
- **Chart.js** - Data visualization library (CDN)
- **Python** - Development server (optional)

## Notes

- All calculations are performed client-side (in your browser)
- No internet connection required after initial load (except for Chart.js)
- Data is stored temporarily in browser memory (not saved to disk)
- Fully responsive design works on desktop and mobile devices

## Support

For issues or questions, check the browser console (F12) for error messages.

---

**Application Version:** 1.0  
**Last Updated:** 2026
