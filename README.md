Python Weather Forecast Application
Project Description

This is a Python-based Weather Forecast Application that retrieves weather information using the OpenWeather REST API.

Users can enter a city name and view:

Temperature in Celsius
Humidity percentage
Short weather forecast
Forecast date and time
Technologies Used
Python
Tkinter
Requests
JSON
OpenWeather API
Python-dotenv
Installation
Install Python 3.
Install the required libraries:

pip install -r requirements.txt

Create a .env file in the project directory.
Add your OpenWeather API key:

OPENWEATHER_API_KEY=your_api_key

Run the application:

python weather_app.py

API Integration

The application sends a GET request to the OpenWeather 5-day forecast endpoint.

It uses requests to retrieve JSON data and extracts temperature, humidity, and weather descriptions.

Security

The API key is stored in an environment file (.env) rather than directly in the Python source code.

The .env file is excluded from Git using .gitignore.

Error Handling

The application handles:

Invalid city names
Invalid or inactive API keys
Internet connection errors
Request timeouts
API rate limits
Unexpected JSON responses
Caching

Weather results are cached for 10 minutes to reduce unnecessary API requests.

Author
