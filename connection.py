from sqlalchemy import create_engine
from dotenv import load_dotenv
from logger import logging 
from datetime import datetime 
from timelog import timetaken
import os 


def database_connection():
    try:
        start_time = datetime.now()
        load_dotenv()
        connecting_string = os.getenv('connection_string')
        conn = create_engine(connecting_string)
        timetaken(start_time,"Connecting Database")
        logging.info("Database is Connected Sucessfully")
        return conn
    except Exception as e:
        logging.error(f"error occured: {e}")


if __name__ == "__main__":
    database_connection()