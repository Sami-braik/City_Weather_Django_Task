# 🌤️ City Weather App

A simple Django app that shows the current temperature and time for a city.

## 🎯 Why I built this project

I built this project to practice:

- Creating a web app with Django.
- Getting data from an external API.
- Saving and reading data from a database.
- Connecting a webpage to a Django endpoint with JavaScript.

## ⚙️ How it works

1. Enter a city name on the webpage.
2. The app checks the database for the city’s coordinates.
3. If the city is not saved, the app gets its coordinates from Open-Meteo and saves them.
4. The app uses the coordinates to get the current weather.
5. The page displays the temperature and time.

## 🧰 Technologies

- Python and Django
- HTML, Bootstrap, and JavaScript
- SQL Server
- Open-Meteo API

## 📁 Main code files
- `city/views.py` — displays the webpage and handles the weather request.
- `city/weather_service.py` — controls the process of finding the city and getting its weather.
- `city/weather_api.py` — communicates with the Open-Meteo API.
- `city/city_repository.py` — reads and saves city coordinates in the database.
- `city/models.py` — defines the City database model.
- `city/templates/index.html` — contains the webpage.
- `city/static/assets/index.js` — checks the input and displays the weather.

## ✨ What I learned
This project helped me practice connecting Django, a database, a webpage, and an external API in one application.
