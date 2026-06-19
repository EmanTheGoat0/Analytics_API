Premier League Analytics API

Overview

This project is a robust, lightweight RESTful API built with FastAPI that serves processed offensive efficiency metrics for Premier League football teams.

It demonstrates a decoupled backend architecture where data processing logic (using Pandas) is separated from the web serving layer, allowing for scalable, real-time data consumption via standard JSON endpoints.

Features

Modular Architecture: Clean separation of concerns between the data engine (data_model.py) and the API routes (main.py).

FastAPI Implementation: Utilizes modern Python asynchronous web frameworks for high performance and automatic documentation generation.

Data Processing: Integrates Pandas dataframes seamlessly into a web-serving environment.

Interactive Documentation: Features auto-generated Swagger UI for easy endpoint testing.

Tech Stack

Python 3

FastAPI: Web framework

Uvicorn: ASGI web server

Pandas: Data manipulation

Endpoints

GET /: Welcome message and API status.

GET /teams: Returns a list of all teams available in the dataset.

GET /team-stats/{team_name}: Returns the Expected Goals (xG), Actual Goals, and calculated Offensive Efficiency for the specified team.

How to Run Locally

Clone the repository:

git clone https://github.com/EmanTheGoat0/Analytics_API.git
cd Analytics_API


Set up a virtual environment (Recommended):

python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`


Install dependencies:

pip install -r requirements.txt


Start the server:

uvicorn main:app --reload


Test the API:
Navigate to http://127.0.0.1:8000/docs in your browser to access the interactive Swagger UI.