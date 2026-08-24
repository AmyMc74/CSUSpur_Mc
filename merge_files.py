# -*- coding: utf-8 -*-
"""
Created on Thu Aug  6 12:38:24 2026

@author: Willis Lab
"""

import os
import pandas as pd

#specific folder path ***change file path for each data set***
aug_2025 = r"C:/Users/c836927211/OneDrive/CSU_SPUR_Mc/working_data/AUG2025_raw_data/2b_205b_o3"

df_list = []

#loop thru files in 2b_205b_o3 ***update for each run***
for file in os.listdir(aug_2025):
    if file.endswith('.csv'): 
        full_path = os.path.join(aug_2025, file)
        df_list.append(pd.read_csv(full_path))
        
if df_list:
    master_o3a = pd.concat(df_list, ignore_index=True)
    
    #saves fthe final file inside same folder
    output_path = os.path.join(aug_2025, 'master_o3a_AUG25.csv')
    master_o3a.to_csv(output_path, index=False)