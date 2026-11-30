from db import get_file_suffix
import pandas as pd
import numpy as np
import sqlite3
import streamlit as st
from datetime import datetime, timezone

conn = sqlite3.connect("vehicle_history.db")
#file_suffix=get_file_suffix(r"C:\Users\HMGICS\OneDrive - HyundaiMotorAPAC\Desktop backup\Working Files\GIT files\soff_dashboard\SOFF - Mag\data\defect_status_261030_131839.csv")
table_name = 'bucket_history'

def file_date_check(table_name, csv_file_path):
    #Used to check the file name in db against csv file being uploaded
    file_suffix = get_file_suffix(csv_file_path)
    cursor = conn.execute (
    f"""
    SELECT COUNT(*) FROM {table_name}
    WHERE file_name = ?

    """, (file_suffix,)
    )
    count = cursor.fetchone()[0] #fetches the first result from sql query
    if count == 0:
        st.write(file_suffix)
        #return(True, file_suffix)
    else:
        st.warning("The .csv file already exists in the database")
        return(False, None)               

file_date_check("defect_history",r"C:\Users\HMGICS\Downloads\defect_status_261119_170933.csv")

#file_date_check(table_name,r"C:\Users\HMGICS\OneDrive - HyundaiMotorAPAC\Desktop backup\Working Files\GIT files\soff_dashboard\SOFF - Mag\data\defect_status_261030_131839.csv")

# bucket check logic
# bucket_suffix = get_file_suffix(filename)
# if file_date_check("bucket_history", bucket_suffix):
#     continue
# else(
#     load_once
# )