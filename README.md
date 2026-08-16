# 🌊 Tidalis — Real-Time Water Quality Monitoring System

Tidalis is a real-time water quality monitoring system built for coastal and marine environments. It continuously collects sensor data, stores it securely, and displays live insights through a public dashboard — flagging unsafe water conditions the moment they occur, rather than relying on slow, manual testing.

Built for the **Blue Economy** track — National Startup Summit 2026, Thoothukudi.

## The Problem

Coastal and aquaculture communities depend on stable water conditions for fisheries, aquaculture, and marine ecosystems. Traditional water testing is manual, infrequent, and reactive — by the time a problem is noticed, fish stock or marine life may already be affected. Tidalis makes monitoring continuous and automatic.

## Live Links

- **Dashboard:** [tidalis-dashboard.netlify.app](https://tidalis-dashboard.netlify.app)
- **Backend API:** [tidalis-water-quality-backend.onrender.com/api/readings/](https://tidalis-water-quality-backend.onrender.com/api/readings/)
- **Repository:** [github.com/Jaziya04/tidalis-water-quality-backend](https://github.com/Jaziya04/tidalis-water-quality-backend)

## Features

- 📡 **Live sensor ingestion** — secured API endpoint accepting real-time pH and temperature readings
- 🔐 **API key authentication** — only authorized devices can submit data
- 📊 **Live dashboard** — auto-refreshing current readings, historical trend chart, and reading log
- ⚠️ **Automatic safety alerts** — flags readings outside safe pH ranges in real time
- ☁️ **Fully deployed** — backend on Render, frontend on Netlify, both publicly accessible
- 🧠 **ML integration (in progress)** — replacing simple thresholds with a trained classification model for predictive water safety analysis

## Tech Stack

**Backend:** Django, Django REST Framework, Gunicorn
**Frontend:** HTML, CSS, JavaScript, Chart.js
**Hosting:** Render (backend), Netlify (frontend)
**Hardware:** ESP32 microcontroller with pH and temperature sensors
**Version Control:** Git, GitHub

## System Architecture
## Running Locally

```bash
git clone https://github.com/Jaziya04/tidalis-water-quality-backend.git
cd tidalis-water-quality-backend
python -m venv venv
venv\Scripts\activate       # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `sensors/frontend/index.html` in a browser to view the dashboard locally (update the API URL inside if pointing to a local server).

## Testing the API

```bash
# View all readings
curl https://tidalis-water-quality-backend.onrender.com/api/readings/

# Submit a new reading (requires API key)
curl -X POST https://tidalis-water-quality-backend.onrender.com/api/readings/ \
  -H "X-API-KEY: your-api-key" \
  -H "Content-Type: application/json" \
  -d '{"device_id": "test-node-01", "temperature": 25.0, "ph": 7.1}'
```

## Team

Built by Jaziya and team for the National Startup Summit 2026 Hackathon (Blue Economy Track).