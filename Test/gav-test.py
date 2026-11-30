import pandas as pd
import numpy as np
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

conn = sqlite3.connect("vehicle_history.db")

file_path = r"C:\Users\HMGICS\OneDrive - HyundaiMotorAPAC\Desktop backup\Working Files\GIT files\soff_dashboard\SOFF - Mag\data\defect_status_261030_131839.csv"

def get_file_suffix(file_path, length = 13):
    """Return the last 'length' characters of the file name, excluding .csv.
    Accepts a pthe string, a Pth, or a streamlit uploaded file. """
    name = getattr(file_path, "name", file_path) # UploadedFile/Path -> .name, str stays as-is
    return Path(name).stem[-length:]

def file_date_check(table_name, csv_file_path):
    #Used to check the file name in db against csv file being uploaded
    import streamlit as st
    for table_name in ['bucket_history','defect_history','part_history']:
        file_suffix = get_file_suffix(csv_file_path)
        cursor = conn.execute (
        f"""
        SELECT MAX(file_name) FROM {table_name}
    
        """)
        db_latest_file = cursor.fetchone()[0] #fetches the first result from sql query
        if file_suffix > db_latest_file:
            return(file_suffix)
        else:
            st.warning("The .csv file uploaded is either a duplicate or outdated file")



# def load_bucket_csv_to_db(csv_file_path):
#     """Load CSV and APPEND to database (keeps old data)"""
    
#     # Load CSV
#     df = pd.read_csv(csv_file_path)

#     # Remove white spaces from columns
#     df.columns = df.columns.str.strip()
    
#     # Bucket logic
#      #new column named bucket = obtain loc_cd from get_bucket function
#     df["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S") #new column name last_updated = current time 
    
#     # Rename columns to match database
#     df.rename(columns={"BODY_NO": "body_no", "BUCKET": "bucket", "SUB_BUCKET": "sub_bucket", "STATUS": "status"}, inplace=True)

#     # Map code to description using master tables
#     master_df = pd.read_csv("data/master_codes.csv")
#     master_df.columns = master_df.columns.str.strip()
#     code_dict = dict(zip(master_df["Code"].astype(str), master_df["English"]))
#     df["sub_bucket_nm"] = df["sub_bucket"].map(code_dict)
#     df["status_nm"] = df["status"].map(code_dict)
#     df["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
#     df = sort_by_te1(df, conn)
#     df.to_sql(
#         "bucket_history",
#         conn,
#         if_exists="append",
#         index=False
#     )
#     conn.commit()
    
#     return len(df)  


def load_defect_csv_to_db(csv_file_path):
    df = pd.read_csv(csv_file_path)
    df.columns = df.columns.str.strip()
    keep_cols = ["UNIQUE_ID",
        "BODY_NO",
        "MAIN_PROC_CD",
        "SUB_PROC_CD",
        "INSPEC_PART_CD",
        "FAULT_CD",
        "DTL_PART_CD",
        "USE_YN",
        "STN_GRP_CD",
        "STN_CD",
        "FAULT_INPUT_TYPE",
        "FAULT_TYPE",
        "INSPECTOR_ID",
        "FAULT_INPUT_DATE",
        "FAULT_INPUT_DT",
        "INSPEC_INFO_YN",
        "ROUND_CD",
        "REPAIR_YN",
        "REPAIR_DT",
        "REPAIRER_ID",
        "REPAIR_SITE_CD",
        "REPAIR_INFO_YN",
        "REPAIR_START_DT",
        "REPAIR_END_DT",
        "CONFIRM_YN",
        "CONFIRM_DT",
        "CONFIRMER_ID",
        "RESP1_CD",
        "RESP2_CD",
        "MAIN_INSPEC_DATE",
        "MAIN_INSPEC_DT",
        "REG_ID",
        "REG_DT",
        "CHG_ID",
        "CHG_DT"]
    df = df[keep_cols]
    df.columns = [col.lower() for col in df.columns]

    # Convert all date/time columns to 'YYYY-MM-DD HH:MM:SS' (or date-only)
    for col in DATETIME_COLS:
        df[col] = df[col].map(to_db_datetime)
    for col in DATE_COLS:
        df[col] = df[col].map(lambda v: to_db_datetime(v, date_only=True))

    # Map code to description using master tables
    master_df = pd.read_csv("data/master_codes.csv")
    master_df.columns = master_df.columns.str.strip()
    code_dict = dict(zip(master_df["Code"].astype(str), master_df["English"]))

    cols = ["body_no", "sub_proc_cd", "inspec_part_cd", "fault_cd", "dtl_part_cd", "stn_cd", "fault_input_dt"]

    df["unique_id"] = df[cols].fillna("").astype(str).agg("_".join, axis=1)
    df["inspec_part_nm"] = df["inspec_part_cd"].map(code_dict)
    df["fault_nm"] = df["fault_cd"].map(code_dict)
    df["dtl_part_nm"] = df["dtl_part_cd"].map(code_dict)
    df["stn_grp_nm"] = df["stn_grp_cd"].map(code_dict)
    df["stn_nm"] = df["stn_cd"].map(code_dict)
    df["last_updated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    df["defect_status"] = df.apply(get_defect_status, axis=1)
    #df["prev_defect_status"] = df.apply(get_status_changes, axis=1)
    df["file_name"] = get_file_suffix(csv_file_path)


    # Map employee id to name
    emp_df = pd.read_csv("data/employee_master_list.csv", dtype=str)
    emp_df.columns = emp_df.columns.str.strip()
    employee_dict = dict(zip(
    emp_df["User/Employee ID"].str.strip(),
    emp_df["First Name"],
))
    df["inspector_nm"] = df["inspector_id"].map(employee_dict)
    df["repairer_nm"] = df["repairer_id"].map(employee_dict)
    df["confirmer_nm"] = df["confirmer_id"].map(employee_dict)
    
    df = sort_by_te1(df, conn)
    df.to_sql(
        "defect_history",
        conn,
        if_exists="append",
        index=False
    )

    conn.commit()

    return len(df)

testA=get_file_suffix("C:\\Users\\HMGICS\\OneDrive - HyundaiMotorAPAC\\Desktop backup\\Working Files\\GIT files\\soff_dashboard\\SOFF - Mag\\data\\bucket_status_261028_170143.csv")
print(type(testA))
#target_path = 'C:\Users\HMGICS\OneDrive - HyundaiMotorAPAC\Desktop backup\Working Files\GIT files\soff_dashboard\SOFF - Mag\data\bucket_status_261028_170143.csv'