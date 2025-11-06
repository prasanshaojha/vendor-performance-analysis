from datetime import datetime 
from logger import logging


def timetaken(starttime, message):
    try:
        duration = datetime.now() - starttime
        minute = duration / 60
        return logging.info(f"time taken for {message} : {minute} minutes")
    except Exception as e:
        logging.error(f"Error Occur: {e}")

if __name__ == "__main__":
    starttime = datetime.now()
    timetaken(starttime, 'testing database')