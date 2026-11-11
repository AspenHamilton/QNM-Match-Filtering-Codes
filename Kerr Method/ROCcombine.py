# -*- coding: utf-8 -*-
"""
Created on Wed Jul 22 11:57:16 2026

@author: Aspen
"""
## PLOT ROC FOR EACH CASE AT TWO NOISE SEARCH RANGES
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as stat

modes = np.array([ [2,2,0], [2,2,1], [2,1,0], [2,0,0], [3,3,0], [3,2,0], [4,4,0] ])
modecase = 1   # CHOOSE WHICH SECOND MODE
mode = np.array([ modes[0], modes[modecase] ]) #of the filter

opout1 = pd.read_csv(f'NoiseOutput_68.343_0.68_{mode[0]}_{mode[1]}.csv')
opout2 = pd.read_csv(f'NoiseOutput_60-80_0.5-0.8_{mode[0]}_{mode[1]}.csv')

num = 2
## CALCULATING FAP
res1 = stat.cumfreq(2*opout1.iloc[:,3], numbins=100) #CUMULATIVE HISTOGRAM DATA
Q1 = res1.lowerlimit + np.linspace(0, res1.binsize*res1.cumcount.size,res1.cumcount.size + 1) #QVALUES
res2 = stat.cumfreq(2*opout2.iloc[:,3], numbins=100) #CUMULATIVE HISTOGRAM DATA
Q2 = res2.lowerlimit + np.linspace(0, res2.binsize*res2.cumcount.size,res2.cumcount.size + 1) #QVALUES

FAP1 = 1-(res1.cumcount/len(opout1.iloc[:,3]))
FAP2 = 1-(res2.cumcount/len(opout2.iloc[:,3]))
## CALCULATING DETECTION PROBABILITY
DP12 = np.array([])
DP13 = np.array([])
DP14 = np.array([])
DP15 = np.array([])
DP16 = np.array([])
DP17 = np.array([])
DP22 = np.array([])
DP23 = np.array([])
DP24 = np.array([])
DP25 = np.array([])
DP26 = np.array([])
DP27 = np.array([])
i=len(Q1)
while i>0:
    area12 = 1-sum(np.diff(Q1[:-i])*stat.ncx2.pdf(Q1, 2*num, 2*2)[:-i-1])
    area13 = 1-sum(np.diff(Q1[:-i])*stat.ncx2.pdf(Q1, 2*num, 3*3)[:-i-1])
    area14 = 1-sum(np.diff(Q1[:-i])*stat.ncx2.pdf(Q1, 2*num, 4*4)[:-i-1])
    area15 = 1-sum(np.diff(Q1[:-i])*stat.ncx2.pdf(Q1, 2*num, 5*5)[:-i-1])
    area16 = 1-sum(np.diff(Q1[:-i])*stat.ncx2.pdf(Q1, 2*num, 6*6)[:-i-1])
    area17 = 1-sum(np.diff(Q1[:-i])*stat.ncx2.pdf(Q1, 2*num, 7*7)[:-i-1])
    area22 = 1-sum(np.diff(Q2[:-i])*stat.ncx2.pdf(Q2, 2*num, 2*2)[:-i-1])
    area23 = 1-sum(np.diff(Q2[:-i])*stat.ncx2.pdf(Q2, 2*num, 3*3)[:-i-1])
    area24 = 1-sum(np.diff(Q2[:-i])*stat.ncx2.pdf(Q2, 2*num, 4*4)[:-i-1])
    area25 = 1-sum(np.diff(Q2[:-i])*stat.ncx2.pdf(Q2, 2*num, 5*5)[:-i-1])
    area26 = 1-sum(np.diff(Q2[:-i])*stat.ncx2.pdf(Q2, 2*num, 6*6)[:-i-1])
    area27 = 1-sum(np.diff(Q2[:-i])*stat.ncx2.pdf(Q2, 2*num, 7*7)[:-i-1])
    DP12 = np.append(DP12, area12)
    DP13 = np.append(DP13, area13)
    DP14 = np.append(DP14, area14)
    DP15 = np.append(DP15, area15)
    DP16 = np.append(DP16, area16)
    DP17 = np.append(DP17, area17)
    DP22 = np.append(DP22, area22)
    DP23 = np.append(DP23, area23)
    DP24 = np.append(DP24, area24)
    DP25 = np.append(DP25, area25)
    DP26 = np.append(DP26, area26)
    DP27 = np.append(DP27, area27)
    i=i-1

colours = np.array(['tab:orange','tab:blue','tab:green','tab:pink','tab:red','tab:purple','tab:brown','tab:olive','tab:gray','tab:cyan'])
## PLOTTING ROC
fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)
"""
ax.plot(FAP1, 
        DP12[1:],
        color = "orange",
        linestyle = "-",
        label = "SNR=2")
ax.plot(FAP2, 
        DP22[1:],
        color = "orange",
        linestyle = "--")
"""
ax.plot(FAP1, 
        DP13[1:],
        color = "tab:pink",
        label = "SNR=3")

ax.plot(FAP2, 
        DP23[1:],
        color = "magenta",
        linestyle = "--")

ax.plot(FAP1, 
        DP14[1:],
        color = "tab:blue",
        label = "SNR=4")

ax.plot(FAP2, 
        DP24[1:],
        color = "royalblue",
        linestyle = "--")

ax.plot(FAP1, 
        DP15[1:],
        color = "tab:red",
        label = "SNR=5")

ax.plot(FAP2, 
        DP25[1:],
        color = "black",
        linestyle = "--")

ax.plot(FAP1,
        DP16[1:],
        color = "tab:orange",
        label = "SNR=6")

ax.plot(FAP2,
        DP26[1:],
        color = "orangered",
        linestyle = "--")
"""
ax.plot(FAP1,
        DP17[1:],
        color = "royalblue",
        label = "SNR=7")
ax.plot(FAP2,
        DP27[1:],
        color = "royalblue",
        linestyle = "--")
"""
ax.set_xlabel("False Alarm Probability") 
ax.set_ylabel("Detection Probability")
ax.set_xlim(-0.005,0.1)
ax.set_ylim(0,1)
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":35})
plt.legend(loc=4)
if num==1:
    plt.title(f'{mode}')
    #plt.savefig(f'ROC_{mode}.png', bbox_inches='tight')
if num==2:
    plt.title(f'{mode[0]} {mode[1]}')
    plt.savefig(f'ROC_{mode[0]}_{mode[1]}Tog.png', bbox_inches='tight')
if num==3:
    plt.title(f'{mode[0]} {mode[1]} {mode[2]}')
    #plt.savefig(f'ROC_{mode[0]}_{mode[1]}_{mode[2]}.png', bbox_inches='tight')
plt.show()

#%%  PLOTTING ROC FOR DIFFERENT AMPLITUDE CASES
modes = np.array([ [2,2,0], [2,2,1], [2,1,0], [2,0,0], [3,3,0], [3,2,0], [4,4,0] ])
modecase = 1  # CHOOSE WHICH SECOND MODE
mode = np.array([ modes[0], modes[modecase] ]) #of the filter

opoutN = pd.read_csv(f'NoiseOutput_68.343_0.68_{mode[0]}_{mode[1]}.csv')
opout2 = pd.read_csv(f'20Output_FilSig{mode[0]}{mode[1]}_5-50_1000_68.343_0.68.csv')
opout15 = pd.read_csv(f'150Output_FilSig{mode[0]}{mode[1]}_5-50_1000_68.343_0.68.csv')
opout5 = pd.read_csv(f'HalfOutput_68.343_0.68_{mode[0]}_{mode[1]}.csv')
opout10 = pd.read_csv(f'Output_68.343_0.68_{mode[0]}_{mode[1]}.csv')

num = 2
j=0
loop = 1000

res = stat.cumfreq(2*opoutN.iloc[:,3], numbins=100) #CUMULATIVE HISTOGRAM DATA
Q = res.lowerlimit + np.linspace(0, res.binsize*res.cumcount.size,res.cumcount.size + 1) #QVALUES

FAP = 1-(res.cumcount/len(opoutN.iloc[:,3]))

#DP Calc
kde2 = stat.gaussian_kde(opout2.iloc[int(j*loop):int((j+1)*loop),3]) #CALCULATES A DISTRIBUTION THAT CAN BE PLOT
line2 = kde2(Q)
kde5 = stat.gaussian_kde(opout5.iloc[int(j*loop):int((j+1)*loop),3]) #CALCULATES A DISTRIBUTION THAT CAN BE PLOT
line5 = kde5(Q)
kde10 = stat.gaussian_kde(opout10.iloc[int(j*loop):int((j+1)*loop),3]) #CALCULATES A DISTRIBUTION THAT CAN BE PLOT
line10 = kde10(Q)
kde15 = stat.gaussian_kde(opout15.iloc[int(j*loop):int((j+1)*loop),3]) #CALCULATES A DISTRIBUTION THAT CAN BE PLOT
line15 = kde15(Q)

DP2 = np.array([])
DP5 = np.array([])
DP10 = np.array([])
DP15 = np.array([])
i=len(Q)
while i>0:
    area2 = 1-sum(np.diff(Q[:-i])*line2[:-i-1])
    DP2 = np.append(DP2, area2)
    area5 = 1-sum(np.diff(Q[:-i])*line5[:-i-1])
    DP5 = np.append(DP5, area5)
    area10 = 1-sum(np.diff(Q[:-i])*line10[:-i-1])
    DP10 = np.append(DP10, area10)
    area15 = 1-sum(np.diff(Q[:-i])*line15[:-i-1])
    DP15 = np.append(DP15, area15)
    
    i=i-1

fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)
ax.plot(FAP, 
        DP2[1:],
        color="tab:red",
        linestyle = "-.",
        label = "20%")
ax.plot(FAP, 
        DP5[1:],
        color="tab:red",
        linestyle = "--",
        label = "50%")
ax.plot(FAP, 
        DP10[1:],
        color="tab:red",
        linestyle = "-",
        label = "Standard")
ax.plot(FAP, 
        DP15[1:],
        color="tab:red",
        linestyle = ":",
        label = "150%")
ax.set_xlabel("False Alarm Probability") 
ax.set_ylabel("Detection Probability")
ax.set_ylim(0,1.05)
#ax.set_xlim(-0.0005, 0.01)
plt.title(f'{mode[0]} {mode[1]}')
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":20})
plt.legend()  
#plt.savefig(f'ROCAmpComp_{mode[0]}_{mode[1]}.png', bbox_inches='tight')
plt.show()

