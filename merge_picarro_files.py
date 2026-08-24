# -*- coding: utf-8 -*-
"""
Created on Mon Aug 10 13:02:23 2026

@author: Willis Lab
"""

# -*- coding: utf-8 -*-
"""
Created on Thu Aug  6 12:38:24 2026

@author: Willis Lab
"""

import os
import pandas as pd

#specific folder path ***change file path for each data set***
aug_2025 = r"C:/Users/c836927211/OneDrive/CSU_SPUR_Mc/working_data/AUG2025_raw_data/picarro_g2307_ch2o"

df_list = []

#loop thru files in picarro_g2307_ch2o ***update for each run***
for file in os.listdir(aug_2025):
    if file.endswith('.csv'): 
        full_path = os.path.join(aug_2025, file)
        df_list.append(pd.read_csv(full_path))
        
if df_list:
    master_ch2o = pd.concat(df_list, ignore_index=True)
    
    #saves fthe final file inside same folder
    output_path = os.path.join(aug_2025, 'master_ch2o_AUG25.csv')
    master_ch2o.to_csv(output_path, index=False)