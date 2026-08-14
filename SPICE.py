import pandas as pd # tables: reads the CSV file
import matplotlib.pyplot as plt # plotting
import numpy as np # arrays and the numerical derivative

file_path = r'D:\EDA Lab\25EC01020\data\MOSFET_ID_VDS.csv'
try:
    df = pd.read_csv(file_path)
    print("CSV file successfully loaded!")
    print(df.columns) # ALWAYS check the exact column names
except FileNotFoundError:
    print(f"Error: Could not find '{file_path}'. Check the path and try again.")
    exit()

tox = 10*1e-7 #cm
Na = 1e16 #cm^-3
ni = 1e10 #cm^-3
Qf = 1e12 #cm
w = 4*1e-4
l = 18*1e-6
phi_m = 4.1
un = 400
vt = 0.0259
c_ox = (1e-12/3)/tox
phi_f = vt * np.log(Na / ni)
phi_s = 4.05 + phi_f + 1.12/2
V_fb = phi_m - phi_s - 1.6*1e-19*Qf/c_ox
phi_t = 2*phi_f + 6*vt
si_ox = (np.sqrt(4*phi_f*1.6*1e-19*Na*1e-12)/c_ox)
V_t = V_fb + phi_t + si_ox
Lambda = 0.1

print(f"Vt = {vt:.3f} V")
print(f"Vfb = {V_fb:.3f} V")
print (f"PhiS = {phi_s:.3f} V")
print (f"Phif = {phi_f:.3f} V")
print(f"Phiox = {si_ox:.3f} V")
print(f"Cox = {c_ox:.3e} F/cm^2")
fig, ax = plt.subplots(1,1,figsize=(10, 6)) 

#SPICE-level 1
vGs = [1,2,3]
vDs = np.linspace(0, 4, 100)
i_d = np.array([])
for v_gs in vGs:
    for v_ds in vDs:
        if v_gs - vt >= v_ds:
            i_d = np.append(i_d, un * w / l * (c_ox) * (1+ Lambda * v_ds)* (((v_gs - vt) * v_ds) - (0.5 * (v_ds ** 2))))
        else:
            i_d = np.append(i_d, un * w / l * (c_ox) * (0.5 * (v_gs - vt) ** 2)*(1+ Lambda * v_ds))

    plt.plot(vDs, i_d, label=f'$V_{{GS}}$ = {v_gs} V - spice 1', linewidth=2)
    i_d = np.array([])

plt.xlabel('$V_{DS}$ (V)')
plt.ylabel('$I_D$ (mA)')
plt.title('Output characteristics using spice - 1 without')

alpha = 1 + ( np.sqrt(2* 1e-12 * 1.6 * 1e-19 * Na) / c_ox)/ (2*np.sqrt(phi_f))
print(f"alpha = {alpha:.3f}")
#SPICE-level 3
for v_gs in vGs:
    for v_ds in vDs:
        # print(((v_gs - vt)/alpha),",", v_ds)
        if ((v_gs - vt)/(alpha))> v_ds:
            i_d = np.append(i_d, (un * w / l * (c_ox) *(1+ Lambda * v_ds)* (((v_gs - vt) * v_ds) - (alpha *0.5* (v_ds ** 2)))) )
        else:
            i_d = np.append(i_d, un * (w /(alpha* 2 * l)) * (c_ox) * ( (v_gs - vt) ** 2)*(1 + Lambda * v_ds))

    # ax[1].plot(vDs, i_d, label=f'$V_{{GS}}$ = {v_gs} V', linewidth=2)
    plt.plot(vDs, i_d, label=f'$V_{{GS}}$ = {v_gs} V - spice 3', linewidth=2, linestyle='--')
    i_d = np.array([])

plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(fontsize=9)
plt.tight_layout()
plt.savefig('SPICE_lvl-1 vs 3', dpi=350) # save BEFORE showplt.show()
plt.show()