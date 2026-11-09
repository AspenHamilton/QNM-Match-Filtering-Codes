# -*- coding: utf-8 -*-
"""
Created on Fri Jul 24 14:17:21 2026

@author: Aspen
"""
#A CODE TO PLOT THE FALSE ALARM PROBABILITY AND RECIEVER OPERATION CHARACTERISTIC OF DQ FOR DETECTING 2 MODES

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as stat

#EDIT FOR DESIRED FILE
mode = np.array([ [2,2,0], [4,4,0] ]) #of the filter
Mo = 68.343
aBH = 0.68
snrmin = 5
snrmax = 50
loop = 5000


#READ IN THE FILES
Fin = pd.read_csv(f'Input_Filter{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
Sin = pd.read_csv(f'Input_FilSig{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
FDQ = pd.read_csv(f'Output_Filter{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
SDQ = pd.read_csv(f'Output_FilSig{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')

loop = int(len(FDQ.iloc[:,0])/len(Fin.iloc[:,0]))
if len(FDQ.iloc[0])==8:
    num=1
if len(FDQ.iloc[0])==10:
    num=2
if len(FDQ.iloc[0])==12:
    num=3
if len(Fin.iloc[0])==7:
    signum=1
if len(Fin.iloc[0])==11:
    signum=2
if len(Fin.iloc[0])==15:
    signum=3
snrran = Fin.iloc[:,0]



#FAP
fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)
k=0
while k<len(snrran):
    snr = snrran[k]
    
    res = stat.cumfreq(FDQ.iloc[int(k*loop):int((k+1)*loop),5], numbins=100) #CUMULATIVE HISTOGRAM DATA
    Q = res.lowerlimit + np.linspace(0, res.binsize*res.cumcount.size,res.cumcount.size + 1) #QVALUES TO PLOT
    
    ax.semilogy(Q[:-1]/2, 
                1-(res.cumcount/loop),
                label=f'SNR={snr}')
    k=k+1
ax.set_xlabel("DQ")
ax.set_ylabel('False Alarm Probability')
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":20})
plt.legend()
plt.tight_layout()    
if num==1:
    fig.suptitle(f'{mode[0]}', fontsize=35)
    plt.savefig(f'DQFAP_FilSig{mode[0]}_{np.min(snrran)}-{np.max(snrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==2:
    fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=35)
    if num==signum:
        plt.savefig(f'DQFAP_FilSig{mode[0]}{mode[1]}_{np.min(snrran)}-{np.max(snrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'DQFAP_Filter{mode[0]}{mode[1]}_{np.min(snrran)}-{np.max(snrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==3:
    fig.suptitle(f'{mode[0]}, {mode[1]}, and {mode[2]}', fontsize=35)
    if num==signum:
        plt.savefig(f'DQFAP_FilSig{mode[0]}{mode[1]}{mode[2]}_{np.min(snrran)}-{np.max(snrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'DQFAP_Filter{mode[0]}{mode[1]}{mode[2]}_{np.min(snrran)}-{np.max(snrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

#ROC
fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)
k=0
while k<len(snrran):
    snr = snrran[k]
    
    #FAP Calc
    res = stat.cumfreq(FDQ.iloc[int(k*loop):int((k+1)*loop),5], numbins=100) #CUMULATIVE HISTOGRAM DATA
    Q = res.lowerlimit + np.linspace(0, res.binsize*res.cumcount.size,res.cumcount.size + 1) #QVALUES
    FAP = 1-(res.cumcount/loop)
    
    #DP Calc
    kde = stat.gaussian_kde(SDQ.iloc[int(k*loop):int((k+1)*loop),5]) #CALCULATES A DISTRIBUTION THAT CAN BE PLOT
    line = kde(Q)
    
    DP = np.array([])
    i=len(Q)
    while i>0:
        area = 1-sum(np.diff(Q[:-i])*line[:-i-1])
        DP = np.append(DP, area)
        i=i-1
    
    ax.plot(FAP, 
            DP[1:],
            label = f'SNR={snr}')
    k=k+1
ax.set_xlabel("False Alarm Probability") 
ax.set_ylabel("Detection Probability")
ax.set_ylim(0,1.05)
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":20})
plt.legend(loc=4)  
if num==1:
    fig.suptitle(f'{mode[0]}', fontsize=35)
    plt.savefig(f'DQROC_FilSig{mode[0]}_{np.min(snrran)}-{np.max(snrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==2:
    fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=35)
    if num==signum:
        plt.savefig(f'DQROC_FilSig{mode[0]}{mode[1]}_{np.min(snrran)}-{np.max(snrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'DQROC_Filter{mode[0]}{mode[1]}_{np.min(snrran)}-{np.max(snrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==3:
    fig.suptitle(f'{mode[0]}, {mode[1]}, and {mode[2]}', fontsize=35)
    if num==signum:
        plt.savefig(f'DQROC_FilSig{mode[0]}{mode[1]}{mode[2]}_{np.min(snrran)}-{np.max(snrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'DQROC_Filter{mode[0]}{mode[1]}{mode[2]}_{np.min(snrran)}-{np.max(snrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()
