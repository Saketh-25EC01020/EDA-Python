import pandas as pd # tables: reads the CSV file
import matplotlib.pyplot as plt # plotting
import numpy as np # arrays and the numerical derivative

file_path = r'D:\EDA Lab\25EC01020\data\Diode_IV_Temperature.csv'

try:
    df = pd.read_csv(file_path)
    print("CSV file successfully loaded!")
    print(df.columns) # ALWAYS check the exact column names
except FileNotFoundError:
    print(f"Error: Could not find '{file_path}'. Check the path and try again.")
    exit()

plt.figure(1, figsize = (10,7))

for temp, group in df.groupby('T (C)'):
    plt.plot(
    group['V (V)'], # x data
    group['I (mA)'], # y data
    marker='o', # a dot at every measured point
    linewidth=2, # thicker line
    label=f'$T$ = {temp} C' # legend entry; {{ }} escapes a brace
    )
plt.title('Diode IV Charecteristics at diff Temperatures, $I$ (mA), $V$ (V)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Voltage across Diode, $V$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Current, $I$ (mA)', fontsize=12, labelpad=10)
plt.legend(title='Temperature', title_fontsize='11', loc='upper left', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout() # stop labels being clipped
plt.savefig('IV_Characteristics', dpi=350) # save BEFORE plt.show()

plt.show()