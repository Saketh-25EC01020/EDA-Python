import pandas as pd # tables: reads the CSV file
import matplotlib.pyplot as plt # plotting
import numpy as np # arrays and the numerical derivative

file_path = r'D:\EDA Lab\25EC01020\data\MOSFET_ID_VGS.csv'

try:
    df = pd.read_csv(file_path)
    print("CSV file successfully loaded!")
    print(df.columns) # ALWAYS check the exact column names
except FileNotFoundError:
    print(f"Error: Could not find '{file_path}'. Check the path and try again.")
    exit()

plt.figure(1, figsize=(10, 6))

for v_gs, group in df.groupby('V_GS (V)'):
    plt.plot(
    group['V_DS (V)'], # x data
    group['I_D (mA)'], # y data
    marker='o', # a dot at every measured point
    linewidth=2, # thicker line
    label=f'$V_{{GS}}$ = {v_gs} V' # legend entry; {{ }} escapes a brace
    )

plt.title('MOSFET Output Characteristics ($I_D$ vs $V_{DS}$)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Drain Current, $I_D$ (mA)', fontsize=12, labelpad=10)
plt.legend(title='Gate-Source Voltage', title_fontsize='11', loc='upper left', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout() # stop labels being clipped
plt.savefig('id_vds.png', dpi=300) # save BEFORE plt.show()

plt.figure(2, figsize=(10, 6))

for v_gs, group in df.groupby('V_GS (V)'):
    v_ds = group['V_DS (V)']
    i_d = group['I_D (mA)']

    did_dvds = np.gradient(i_d, v_ds) # numerical derivative

    plt.plot(
        v_ds,
        did_dvds,
        marker='s',
        linestyle='--',
        linewidth=2,
        label=f'$V_{{GS}}$ = {v_gs} V'
    )

plt.title('MOSFET Differential Output Conductance ($g_d = dI_D/dV_{DS}$)',
    fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Conductance, $g_d$ (mS or mA/V)', fontsize=12, labelpad=10)
plt.legend(title='Gate-Source Voltage', loc='upper right', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('gd_vds.png', dpi=300)

plt.show()

fig, ax = plt.subplots(1, 2, figsize=(11, 4.2)) # two panels side by side
v_t = np.array([])
for v_ds, g in df.groupby('V_DS (V)'):
    g = g.sort_values('V_GS (V)') # ALWAYS sort the sweep axis
    gm = np.gradient(g['I_D (mA)'], g['V_GS (V)'])
    highslope_gm = np.where(gm > 0.7 * gm.max())[0][0] # index from which the id graph goes almost straight
    coef = np.polyfit(g['V_GS (V)'][highslope_gm:], g['I_D (mA)'][highslope_gm:], 1)
    gm_max = 0
           
    v_t_t = -coef[1]/coef[0] # threshold voltage from linear extrapolation
    
    v_t = np.append(v_t, v_t_t)
    polynomial = np.poly1d(coef)

    # 3. Define an extended X-range for extrapolation (e.g., up to x=10)
    x_extended = np.linspace(1, 5, 100)
    y_extrapolated = polynomial(x_extended)

    if gm_max < gm.max():
        gm_max = gm.max()
        v_gs_gm_max = g['V_GS (V)'].iloc[gm.argmax()]

    # 4. Plot the results
    # plt.scatter(x, y, color='blue', label='Original Data')
    ax[0].plot(x_extended, y_extrapolated, linestyle='--', label='Extrapolated Line')
    ax[0].plot(g['V_GS (V)'], g['I_D (mA)'], linewidth=2,
    label=f'$V_{{DS}}$ = {v_ds} V')
    ax[1].plot(g['V_GS (V)'], gm, linewidth=2,
    label=f'$V_{{DS}}$ = {v_ds} V')
ax[0].set_ylim(-1,df['I_D (mA)'].max() + 0.5)
ax[0].set_title('Transfer characteristics', fontweight='bold')
ax[0].set_xlabel('$V_{GS}$ (V)'); ax[0].set_ylabel('$I_D$ (mA)')
ax[1].set_title('Transconductance $g_m = dI_D/dV_{GS}$', fontweight='bold')
ax[1].set_xlabel('$V_{GS}$ (V)'); ax[1].set_ylabel('$g_m$ (mS)')
ax[1].annotate('Peak $g_m$ ('+ str(round(gm_max, 2)) + "mA/V ," + str(round(v_gs_gm_max, 2))+" V)", xy=(v_gs_gm_max, gm_max), xytext=(v_gs_gm_max + 0.5, gm_max + 0.1),
             arrowprops=dict(facecolor='black', shrink=0.05),)
print(round(v_t.mean(), 2) ,' V is the average threshold voltage')
for a in ax:
    a.grid(True, linestyle='--', alpha=0.6)
    a.legend(fontsize=9)

plt.tight_layout()
plt.savefig('gm_transfer.png', dpi=300) # save BEFORE show
plt.show()
