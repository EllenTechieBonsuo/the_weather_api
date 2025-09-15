from dotenv import load_dotenv
import os
from pymongo import MongoClient

load_dotenv()

mongo_client = MongoClient(os.getenv("MONGO_URI"))


weather_journal_db = mongo_client["Weather Journal"]


# Pick a connection to operate on
weather_forecast_readings = weather_journal_db["weather_forecast_readings"]
user_journal = weather_journal_db["journal"]