# -*- coding: utf-8 -*-
"""
Created on Mon Aug 10 13:33:45 2026

@author: Willis Lab
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


#load file and set target date
CH2O_FILE = "C:/Users/c836927211/OneDrive/CSU_SPUR_Mc/working_data/AUG2025_raw_data/picarro_g2307_ch2o/master_ch2o_AUG25.csv"
TARGET_DATE = "2025-08-10" #***<---change date for specific 24-hour period

#convert utc datetime to local
def load_ch2o_data(filepath):
    df = pd.read_csv(filepath)
    #add format='ISO8601' to correctly parse the UTC string
    df['mountain_time'] = pd.to_datetime(df['utc_datetime'], format='ISO8601').dt.tz_convert('US/Mountain')
    df['date'] = df['mountain_time'].dt.date
    return df.dropna(subset=['mountain_time', 'H2CO'])

#define and draw plot
def plot_single_day(df, target_date):
    """Plot formaldehyde timeseries for one calendar day only."""
    target_date = pd.to_datetime(target_date).date()
    day_data = df[df['date'] == target_date].copy()

#checks for missing data and returns error message
    if day_data.empty:
        print(f"No data found for {target_date}.")
        return
#resample- set the timestamp as teh index temporarily to use Pandas resempling
    day_data = day_data.set_index('mountain_time')

#group in to 1-minut blocks, taking min, max, and median values
    resampled = day_data['H2CO'].resample('1min').agg(['min', 'max', 'median'])

#draw plot
    fig, ax = plt.subplots(figsize=(10, 6))

#plot full data envelope (captues all spikes and drops)
    ax.fill_between(
        resampled.index,
        resampled['min'],
        resampled['max'],
        color='darkorange', 
        alpha=0.3, 
        label='CH$_2$O Range (1min)')

#plot a dark core line to show teh central tendency/trend clearly
    ax.plot(
        resampled.index, 
        resampled['median'],
        color='chocolate', 
        linewidth=1.5, 
        label='CH$_2$O Median')



#ax.scatter(day_data['mountain_time'], day_data['H2CO'], s=15, color='darkorange', label='CH$_2$O measured')

#labels axis
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M', tz='US/Mountain'))
    ax.tick_params(labelsize=12)
    ax.set_xlabel("Time (MT)", fontsize=14)
    ax.set_ylabel("Formaldehyde (ppb)", fontsize=14)
    ax.set_title(f"Formaldehyde Concentration Timeseries 205b {target_date:%m/%d/%Y}", fontsize=16)
    ax.legend(fontsize=12)

#save and show
    fig.tight_layout()
    plt.savefig(f"CH2O_{target_date:%Y%m%d}.png", dpi=200)
    plt.show()

if __name__ == "__main__":
    ch2o = load_ch2o_data(CH2O_FILE)
    plot_single_day(ch2o, TARGET_DATE)