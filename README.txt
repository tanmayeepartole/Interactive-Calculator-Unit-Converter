PYTHON INTERNSHIP PROJECTS 01-05
=================================

REQUIREMENTS
- Python 3.10 or newer
- Internet connection for Projects 04 and 05
- Install packages for Projects 04 and 05:
    python -m pip install requests beautifulsoup4

HOW TO RUN
Open a terminal in this folder and run one file at a time:
    python project01_calculator_converter.py
    python project02_guessing_game_word_counter.py
    python project03_personal_expense_tracker.py
    python project04_web_scraper_headlines_quotes.py
    python project05_weather_app_openweather.py

PROJECT 01
Includes +, -, *, /, km-to-miles, Celsius-to-Fahrenheit, and INR/USD conversion.
The INR/USD rate is an example value (83.5 INR per USD), not a live rate.
Update INR_PER_USD before using it for a real transaction.

PROJECT 02
Guess a random number between 1 and 100. For word counting, create a text file
such as sample.txt in this folder, then enter sample.txt when prompted.

PROJECT 03
Expenses are saved persistently in expenses.csv in this folder. Do not delete
that file if you want to keep your records.

PROJECT 04
Scrapes the first page of quotes from https://quotes.toscrape.com/, a practice
website intended for learning web scraping, and saves them to quotes.csv.
Respect website terms and robots.txt when scraping other websites.

PROJECT 05
Create an OpenWeather account, obtain an API key, and replace
PASTE_YOUR_OPENWEATHER_API_KEY_HERE in project05_weather_app_openweather.py.
This example fetches current weather. A forecast endpoint can be added separately;
the current-weather endpoint does not itself provide a multi-day forecast.
