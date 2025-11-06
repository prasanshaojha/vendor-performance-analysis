import logging 
import os 
from datetime import datetime 

#path of logfolder
log_folder = r"C:\Users\Wlink\Documents\Data_Analyst_Project\inventorydataanalysis\logs"
 
#make folder incase it doesnot exists
os.makedirs(log_folder, exist_ok= True)

# individual log file perday
today = datetime.now().strftime('%y-%m-%d')
log_file = os.path.join(log_folder , f"logfile{today}.log")

logging.basicConfig(
    filename= log_file,
    level = logging.DEBUG,
    format= '%(asctime)s - %(levelname)s - %(message)s',
    filemode= 'a'
)