
# =====================================
# troubleshooting
# =====================================

import sqlite3
import pandas as pd
from utils import get_status_changes
from pathlib import Path

#conn = sqlite3.connect("vehicle_history.db")
#
#changes = get_status_changes(conn)
#
#print("Columns:", changes.columns.tolist())
#print("Rows:", len(changes))
#print(changes.head(10).to_string())
#
#if not changes.empty:
#    print("\nChange counts:")
#    print(changes["change"].value_counts(dropna=False))
#
#conn.close()




def get_file_suffix_parts(file_path, length = 11):
    """Return the first 'length' characters of the file name, excluding .csv.
    Accepts a the string, a Path, or a streamlit uploaded file. """
    name = getattr(file_path, "name", file_path) # UploadedFile/Path -> .name, str stays as-is
    return Path(name).stem[:length:]

print(get_file_suffix_parts("261130 1555 parts"))   # defect_stat
