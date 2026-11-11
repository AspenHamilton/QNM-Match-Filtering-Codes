# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 11:19:42 2026

@author: Aspen
"""
#A CODE TO PLOT THE FALSE ALARM PROBABILITY AND RECIEVER OPERATION CHARACTERISTIC OF Q FOR DETECTING A SIGNAL - one case per plot

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as stat

#EDIT FOR DESIRED FILE
mode = np.array([ [2,2,0], [4,4,0] ]) #of the filter
Mo = 68.343
aBH = 0.68
Momin = 40
Momax = 100
aBHmin = 0
aBHmax = 1
loop = 10000
snr = 5 #desired snr for ROC



#READ IN THE FILES
opin = pd.read_csv(f'NoiseInput_{mode[0]}{mode[1]}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.csv')
opout = pd.read_csv(f'NoiseOutput_{mode[0]}{mode[1]}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.csv')

if len(opout.iloc[0])==8:
    num=1
if len(opout.iloc[0])==10:
    num=2
if len(opout.iloc[0])==12:
    num=3
if len(opin.iloc[0])==7:
    signum=1
if len(opin.iloc[0])==11:
    signum=2
if len(opin.iloc[0])==15:
    signum=3

#Q
fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)
data, bins, _ = ax.hist(2*opout.iloc[:,3], #PLOTS HISTOGRAM OF 2*Qmax
                        bins=100,
                        density=True,
                        color = "lightsteelblue")

kde = stat.gaussian_kde(2*opout.iloc[:,3]) #CALCULATES A DISTRIBUTION THAT CAN BE PLOT
Qplot = np.arange(0,np.max(bins),0.1)
line = kde(Qplot)

ax.plot(Qplot, #PLOTS THE DISTRIBUTION OF THE HISTOGRAM
        line, 
        color = "orangered",
        label = "Actual Distribution")

ax.plot(Qplot, #PLOTS THE CHI^2 DISTRIBUTION FOR COMPARISON
        stat.chi2.pdf(Qplot, 2*num),
        color = "black",
        label = "$\chi ^2$ Distribution")

ax.set_xlabel("$2Q_{max}$") #GRAPH FORMATTING
ax.set_ylabel('Probability Density')
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":20})
plt.legend()
if num==1:
    fig.suptitle(f'{mode[0]}', fontsize=35)
    plt.savefig(f'QHist_FilSig{mode[0]}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==2:
    fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=35)
    if num==signum:
        plt.savefig(f'QHist_FilSig{mode[0]}{mode[1]}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'QHist_Filter{mode[0]}{mode[1]}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==3:
    fig.suptitle(f'{mode[0]}, {mode[1]}, and {mode[2]}', fontsize=35)
    if num==signum:
        plt.savefig(f'QHist_FilSig{mode[0]}{mode[1]}{mode[2]}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'QHist_Filter{mode[0]}{mode[1]}{mode[2]}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

#FALSE ALARM PROBABILITY
res = stat.cumfreq(2*opout.iloc[:,3], numbins=100) #CUMULATIVE HISTOGRAM DATA
Q = res.lowerlimit + np.linspace(0, res.binsize*res.cumcount.size,res.cumcount.size + 1) #QVALUES TO PLOT

fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)

ax.semilogy(Q[:-1]/2, 1-(res.cumcount/len(opout.iloc[:,3])), color="orangered")

ax.set_xlabel("$Q_{max}$") #GRAPH FORMATTING
ax.set_ylabel('False Alarm Probability')
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":20})
plt.legend()
if num==1:
    fig.suptitle(f'{mode[0]}', fontsize=35)
    plt.savefig(f'QFAP_FilSig{mode[0]}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==2:
    fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=35)
    if num==signum:
        plt.savefig(f'QFAP_FilSig{mode[0]}{mode[1]}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'QFAP_Filter{mode[0]}{mode[1]}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==3:
    fig.suptitle(f'{mode[0]}, {mode[1]}, and {mode[2]}', fontsize=35)
    if num==signum:
        plt.savefig(f'QFAP_FilSig{mode[0]}{mode[1]}{mode[2]}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'QFAP_Filter{mode[0]}{mode[1]}{mode[2]}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

#Reciever Operation Characteristic
FAP = 1-(res.cumcount/len(opout.iloc[:,3]))
DP = np.array([])
i=len(Q)
while i>0:
    area = 1-sum(np.diff(Q[:-i])*stat.ncx2.pdf(Q, 2*num, snr*snr)[:-i-1])
    DP = np.append(DP, area)
    i=i-1

fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)

ax.plot(FAP,
        DP[1:],
        color = "orangered",
        label = f"SNR={snr}")

ax.set_xlabel("False Alarm Probability") 
ax.set_ylabel("Detection Probability")
ax.set_xlim(-0.005,0.1)
ax.set_ylim(0,1.05)
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":20})
plt.legend(loc=4)
if num==1:
    fig.suptitle(f'{mode[0]}', fontsize=35)
    plt.savefig(f'QROC_FilSig{mode[0]}_{snr}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==2:
    fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=35)
    if num==signum:
        plt.savefig(f'QROC_FilSig{mode[0]}{mode[1]}_{snr}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'QROC_Filter{mode[0]}{mode[1]}_{snr}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==3:
    fig.suptitle(f'{mode[0]}, {mode[1]}, and {mode[2]}', fontsize=35)
    if num==signum:
        plt.savefig(f'QROC_FilSig{mode[0]}{mode[1]}{mode[2]}_{snr}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'QROC_Filter{mode[0]}{mode[1]}{mode[2]}_{snr}_{Momin}-{Momax}_{aBHmin}-{aBHmax}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()
