# -*- coding: utf-8 -*-
"""
Created on Thu Aug  6 13:46:44 2026

@author: Willis Lab
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


# Load data
o3a_file = "C:/Users/c836927211/OneDrive/CSU_SPUR_Mc/working_data/AUG2025_raw_data/2b_205b_o3/master_o3a_AUG25.csv"
o3a = pd.read_csv(o3a_file)


# Convert UTC -> Mountain time
o3a['mountain_time'] = pd.to_datetime(o3a['utc_datetime']).dt.tz_convert('US/Mountain')


# Clean up (drop rows with missing ozone/time)
o3a = o3a.dropna(subset=['mountain_time', 'ozone'])


# Add a plain calendar-date column (Mountain time)
o3a['date'] = o3a['mountain_time'].dt.date

# Define date to run
TARGET_DATE = "2025-08-10"           # <-- change this for specific day


# Plot specific day 
def plot_single_day(o3a, target_date):
    """Plot ozone timeseries for one calendar day only."""
    target_date = pd.to_datetime(target_date).date()

    # subset to just that day
    day_data = o3a[o3a['date'] == target_date]

    if day_data.empty:
        print(f"No data found for {target_date}. Check TARGET_DATE / date range in file.")
        return

    # build the figure
    fig, ax = plt.subplots(figsize=(10, 6))

    # plot the scatter
    ax.scatter(day_data['mountain_time'], day_data['ozone'],
               s=15, color='darkslateblue', label='O$_3$ measured')

    # format x-axis as time-of-day
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M', tz='US/Mountain')) 
    ax.tick_params(axis='both', labelsize=12)

    # labels/title/legend
    ax.set_xlabel("Time (MT)", fontsize=14)
    ax.set_ylabel("Ozone (ppb)", fontsize=14)
    ax.set_title(f"Ozone Concentration Timeseries 205b {target_date.strftime('%m/%d/%Y')}", fontsize=16)
    ax.legend(fontsize=12)

    # save + show
    fig.tight_layout()
    plt.savefig(f"ozone_{target_date.strftime('%Y%m%d')}.png", dpi=200)
    plt.show()


plot_single_day(o3a, TARGET_DATE)


