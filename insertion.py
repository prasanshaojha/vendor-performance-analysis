from logger import logging 
import os 
from datetime import datetime
from timelog import timetaken
from connection import database_connection
import pandas as pd 


# path of datasets 
path = r'C:\Users\Wlink\Documents\Data_Analyst_Project\inventorydataanalysis\datasets'


def insertion_data(path):
    try:
        conn = database_connection()
        for file in os.listdir(path,conn):
            if file.endswith(".csv"):
                starttime = datetime.now()
                table_name = file.replace(".csv", "")
                logging.info(f"data found: {table_name}")
                csv_data = os.path.join(path,file)
                conn = conn
                chunksize = 100000
                for chunk in pd.read_csv(csv_data,chunksize= chunksize):
                    chunk.to_sql(table_name, conn , if_exists = 'append', index = False)
                    logging.info(f"inserted {chunksize} rows of data in {table_name} ")
                logging.info(f"Data Successfully inserted in {table_name} ")
                timetaken(starttime,f"inserting data inside {table_name}")

            else:
                logging.error("csv not found")
    except Exception as e:
        logging.error(f"{e}")

if __name__ == "__main__":
    insertion_data(path)