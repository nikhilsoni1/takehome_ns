import pandas as pd
import numpy as np

def convert_hour_string_to_seconds(data):
    if pd.isna(data):
        return np.nan
    h, m, s = map(int, data.split(":"))
    return h * 3600 + m * 60 + s

def safe_coerce(x: float, none_value=np.nan):
    if pd.isna(x):
        return none_value
    if x.is_integer():
        return str(int(x))
    return x 
