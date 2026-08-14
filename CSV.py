import pandas as pd
file_path = r'data\MOSFET_ID_VDS.csv'
df = pd.read_csv(file_path)
print(df.head()) # the first five rows
print(df.columns) # the exact column names -- check these!
print(df.shape) # (rows, columns)
print(df.describe()) # min, max, mean of every numeric column


for v_gs, group in df.groupby('V_GS (V)'):
    print("V_GS =", v_gs, "has", len(group), "points")
    # 'group' is itself a small DataFrame with columns V_DS (V), I_D (mA)