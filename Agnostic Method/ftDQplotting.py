# -*- coding: utf-8 -*-
"""
Created on Wed Oct  7 11:21:21 2026

@author: Aspen
"""
## PLOT FAP AND ROC AND DISTRIBUTION FOR DQ FOR EACH MODE CASE SEPARATELY
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as stat

## EDIT FOR DESIRED FILES
modes = np.array([ [2,2,0], [2,2,1], [2,1,0], [2,0,0], [3,3,0], [3,2,0], [4,4,0] ])
Mo = 68.343
aBH = 0.68
snrmin = 5
snrmax = 50
snrdif = 5
loop = 1000

mode = np.array([ modes[0], modes[6] ])

DQ2 = pd.read_csv(f'AranftDQTest2_{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_68.343_0.68.csv')
DQ1 = pd.read_csv(f'AranftDQTest1_{mode[0]}_{snrmin}-{snrmax}_{loop}_68.343_0.68.csv')

dsnrran = np.arange(snrmin, snrmax+snrdif, snrdif)
colours = np.array(['tab:orange','tab:blue','tab:green','tab:pink','tab:red','tab:purple','tab:brown','tab:olive','tab:cyan','tab:gray'])

#Distribution
fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)

ax.hist(DQ2.iloc[int(3*loop):int((3+1)*loop),1],
         bins=100,
         #density=True,
         alpha = 0.5,
         color = "green",
         label = "2 modes")

ax.hist(DQ1.iloc[int(3*loop):int((3+1)*loop),1],
         bins=100,
         #density=True,
         alpha = 0.5,
         color = "blue",
         label = "1 mode")

ax.set_xlabel("DQ") 
ax.set_ylabel('Occurance')
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":20})
fig.subplots_adjust(top=0.94)
fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=25)
plt.legend()
plt.savefig(f'ftDQdistAran_{mode[0]}{mode[1]}_SNR20_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

#FAP
fig = plt.figure(figsize=(15,11))
ax = fig.add_subplot(1,1,1)

k=4
while k<5:#len(dsnrran):
    snr = dsnrran[k]
    res1 = stat.cumfreq(DQ1.iloc[int(k*loop):int((k+1)*loop),1], numbins=100) #CUMULATIVE HISTOGRAM DATA
    Q1 = res1.lowerlimit + np.linspace(0, res1.binsize*res1.cumcount.size,res1.cumcount.size + 1) #QVALUES TO PLOT
    
    ax.semilogy(Q1[:-1], 
                1-(res1.cumcount/loop),
                color = colours[k],
                label=f'SNR={snr}')
    k=k+1

plt.hlines(0.01, 0, 10, color="black")
    
ax.set_xlabel("DQ")
ax.set_ylabel('False Alarm Probability')
ax.set_xlim(0,5.7)
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":35})
#fig.subplots_adjust(top=0.92)
#fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=40)
plt.legend(loc=3)
plt.savefig(f'ftDQFAPAran_{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show 

#ROC
fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)
k=0
while k<len(dsnrran):
    snr = dsnrran[k]
    
    #FAP Calc
    res = stat.cumfreq(DQ1.iloc[int((k)*loop):int((k+1)*loop),1], numbins=100) #CUMULATIVE HISTOGRAM DATA
    Q = res.lowerlimit + np.linspace(0, res.binsize*res.cumcount.size,res.cumcount.size + 1) #QVALUES
    FAP = 1-(res.cumcount/loop)
    
    #DP Calc
    kde = stat.gaussian_kde(DQ2.iloc[int(k*loop):int((k+1)*loop),1]) #CALCULATES A DISTRIBUTION THAT CAN BE PLOT
    line = kde(Q)
    
    DP = np.array([])
    i=len(Q)
    while i>0:
        area = 1-sum(np.diff(Q[:-i])*line[:-i-1])
        DP = np.append(DP, area)
        i=i-1
    
    ax.plot(FAP, 
            DP[1:],
            color = colours[k],
            label = f'SNR={snr}')
    k=k+1
ax.set_xlabel("False Alarm Probability") 
ax.set_ylabel("Detection Probability")
ax.set_ylim(0,1.05)
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":35})
fig.subplots_adjust(top=0.92)
fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=40)
plt.legend()
plt.savefig(f'ftDQROCAran_{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show

