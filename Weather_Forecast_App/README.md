# Weather Forecast App 🌦️

A beginner-friendly Python desktop application that shows the current weather for a city.

## Features
- Search for a city by name
- Shows temperature and feels-like temperature
- Shows humidity and wind speed
- Shows a simple weather description
- Purple-themed Tkinter graphical interface
- Uses free Open-Meteo services (no API key required)

## Requirements
- Python 3
- Internet connection
- `requests` library

## Run in Visual Studio Code

1. Download and extract this project folder.
2. Open the folder in Visual Studio Code.
3. Open the VS Code terminal.
4. Install the required library:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Run the application:

   ```bash
   python app.py
   ```

## Files
- `app.py` - Main Python application
- `requirements.txt` - Required Python library

## How it works
The app first uses the Open-Meteo Geocoding API to find the latitude and longitude of the entered city. It then requests current weather data for those coordinates and displays the result in the window.

## Data source
Open-Meteo: https://open-meteo.com/
