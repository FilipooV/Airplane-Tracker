# Airplane Tracker

A simple Python CLI app for tracking live flight data using the [Aviationstack API](https://aviationstack.com/).

## Features
- Search flights by IATA flight number (e.g., `LO3805`, `SC5512`)
- Displays airline, flight status, departure & arrival airports, and arrival time
- Shows live GPS coordinates, altitude, speed, and a Google Maps link (when available)

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/FilipooV/Airplane-Tracker.git
   cd Airplane-Tracker
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows (PowerShell):
   .\.venv\Scripts\Activate.ps1
   # macOS / Linux:
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file based on `.env.example` and add your Aviationstack API key:
   ```env
   AVIATIONSTACK_API_KEY=your_api_key_here
   ```

## Usage

```bash
python main.py
```

Enter a flight number when prompted (e.g., `SC5512`).