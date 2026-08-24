# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


# load files
ch2o_file = "C:/Users/c836927211/OneDrive/CSU_SPUR_Mc/working_data/AUG2025_raw_data/picarro_g2307_ch2o/master_ch2o_AUG25.csv"
o3a_file = "C:/Users/c836927211/OneDrive/CSU_SPUR_Mc/working_data/AUG2025_raw_data/2b_205b_o3/master_o3a_AUG25.csv"

ch2o = pd.read_csv(ch2o_file)
o3a = pd.read_csv(o3a_file)

# Convert UTC -> Mountain time
ch2o['mountain_time'] = pd.to_datetime(ch2o['utc_datetime'], format='ISO8601').dt.tz_convert('US/Mountain')
o3a['mountain_time'] = pd.to_datetime(o3a['utc_datetime'], format='ISO8601').dt.tz_convert('US/Mountain')

# Set date range
start_date = '2025-08-02'
end_date = '2025-08-05'

ch2o_window = ch2o[(ch2o['mountain_time'] >= start_date) & (ch2o['mountain_time'] < end_date)]
o3a_window = o3a[(o3a['mountain_time'] >= start_date) & (o3a['mountain_time'] < end_date)]

# Remove timezone info for clean plotting
ch2o['mountain_time'] = ch2o['mountain_time'].dt.tz_localize(None)
o3a['mountain_time'] = o3a['mountain_time'].dt.tz_localize(None)

# Find times when solenoid_valves == 1 (use the dataframe, not the filename!)
target_times = ch2o_window.loc[ch2o_window['solenoid_valves'] == 1, ['utc_datetime', 'mountain_time']].sort_values('mountain_time')

# Get nearest O3 measurement for each target time 
o3a_sorted = o3a_window.sort_values('mountain_time')

plot_data = pd.merge_asof(
    target_times,
    o3a_sorted,
    on='mountain_time',
    direction='nearest',
    tolerance=pd.Timedelta('0.1s')  # adjust tolerance to your instrument's sampling interval
).dropna(subset=['ozone'])

# draw plot
fig, ax = plt.subplots(figsize=(10, 6))
plt.plot(plot_data['mountain_time'],
         plot_data['ozone'],
         linestyle='-',
         marker='o',
         color='darkslateblue',
         markersize=6,
         label='Ozone at Zeros')

# format x-axis as time-of-day
ax.xaxis.set_major_formatter(mdates.DateFormatter('%m-%d %H:%M'))
ax.tick_params(axis='both', labelsize=12)
ax.legend(fontsize=12)

# Formatting axes and labels
plt.title('Ozone Concentration when SV=1', fontsize=14, pad=15)
plt.xlabel('Time', fontsize=14)
plt.ylabel('Ozone Concentration (ppb)', fontsize=14)
plt.tight_layout()
plt.show()