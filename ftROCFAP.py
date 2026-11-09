# -*- coding: utf-8 -*-
"""
Created on Mon Aug 24 15:37:08 2026

@author: Aspen
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as stat

modecase = 1
Mo = 68.343
aBH = 0.68
snrmin = 5
snrmax = 50
mult = 1.0
loopnoi = 10000
loop = 1000

snrran = np.arange(snrmin, snrmax+1, 1)
modes = np.array([ [2,2,0], [2,2,1], [2,1,0], [2,0,0], [3,3,0], [3,2,0], [4,4,0] ])

#READ IN THE FILES
Noi = pd.read_csv(f'ftNoise_{loopnoi}_{Mo}_{aBH}.csv')
Noi1 = pd.read_csv(f'ftNoise1_{loopnoi}_{Mo}_{aBH}.csv')
#fund = pd.read_csv(f'ftOutput_{modes[0]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')

opout1 = pd.read_csv(f'ftOutput1.0_{modes[0]}{modes[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
opouth1 = pd.read_csv(f'ftOutput0.5_{modes[0]}{modes[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
opout2 = pd.read_csv(f'ftOutput1.0_{modes[0]}{modes[2]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
opouth2 = pd.read_csv(f'ftOutput0.5_{modes[0]}{modes[2]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
opout3 = pd.read_csv(f'ftOutput1.0_{modes[0]}{modes[3]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
opouth3 = pd.read_csv(f'ftOutput0.5_{modes[0]}{modes[3]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
opout4 = pd.read_csv(f'ftOutput1.0_{modes[0]}{modes[4]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
opouth4 = pd.read_csv(f'ftOutput0.5_{modes[0]}{modes[4]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
opout5 = pd.read_csv(f'ftOutput1.0_{modes[0]}{modes[5]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
opouth5 = pd.read_csv(f'ftOutput0.5_{modes[0]}{modes[5]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
opout6 = pd.read_csv(f'ftOutput1.0_{modes[0]}{modes[6]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
opouth6 = pd.read_csv(f'ftOutput0.5_{modes[0]}{modes[6]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
"""
opout1 = pd.read_csv(f'ftOutput_New_{modes[0]}{modes[1]}_5-50_250_68.343_0.68_100.csv')
opouth1 = pd.read_csv(f'ftOutput_New_half_{modes[0]}{modes[1]}_5-50_250_68.343_0.68.csv')
opout2 = pd.read_csv(f'ftOutput_New_{modes[0]}{modes[2]}_5-50_250_68.343_0.68_100.csv')
opouth2 = pd.read_csv(f'ftOutput_New_half_{modes[0]}{modes[2]}_5-50_250_68.343_0.68.csv')
opout3 = pd.read_csv(f'ftOutput_New_{modes[0]}{modes[3]}_5-50_250_68.343_0.68_100.csv')
opouth3 = pd.read_csv(f'ftOutput_New_half_{modes[0]}{modes[3]}_5-50_250_68.343_0.68.csv')
opout4 = pd.read_csv(f'ftOutput_New_{modes[0]}{modes[4]}_5-50_250_68.343_0.68_100.csv')
opouth4 = pd.read_csv(f'ftOutput_New_half_{modes[0]}{modes[4]}_5-50_250_68.343_0.68.csv')
opout5 = pd.read_csv(f'ftOutput_New_{modes[0]}{modes[5]}_5-50_250_68.343_0.68_100.csv')
opouth5 = pd.read_csv(f'ftOutput_New_half_{modes[0]}{modes[5]}_5-50_250_68.343_0.68.csv')
opout6 = pd.read_csv(f'ftOutput_New_{modes[0]}{modes[6]}_5-50_250_68.343_0.68_100.csv')
opouth6 = pd.read_csv(f'ftOutput_New_half_{modes[0]}{modes[6]}_5-50_250_68.343_0.68.csv')
"""

#opout = np.array([fund.to_numpy(),opout1.to_numpy(),opout2.to_numpy(),opout3.to_numpy(),opout4.to_numpy(),opout5.to_numpy(),opout6.to_numpy(),opouth1.to_numpy(),opouth2.to_numpy(),opouth3.to_numpy(),opouth4.to_numpy(),opouth5.to_numpy(),opouth6.to_numpy()])
opout = np.array([opout1.to_numpy(),opout2.to_numpy(),opout3.to_numpy(),opout4.to_numpy(),opout5.to_numpy(),opout6.to_numpy(),opouth1.to_numpy(),opouth2.to_numpy(),opouth3.to_numpy(),opouth4.to_numpy(),opouth5.to_numpy(),opouth6.to_numpy()])

colours = np.array(['tab:blue','tab:green','tab:orange','tab:red','tab:purple','tab:brown','tab:pink','tab:olive','tab:gray','tab:cyan'])
modes = np.array([ [2,2,0], [2,2,1], [2,1,0], [2,0,0], [3,3,0], [3,2,0], [4,4,0] ])
#%%
loop = 1000
snrran = np.array([5,7,9])
Noi = pd.read_csv('ftNoise_10000_68.343_0.68.csv')
op = pd.read_csv(f'ftOutput1_{modes[0]}{modes[4]}_5-9_1000_68.343_0.68.csv')
oph = pd.read_csv(f'ftOutput0.5_{modes[0]}{modes[4]}_5-9_1000_68.343_0.68.csv')

res = stat.cumfreq(2*Noi.iloc[:,1], numbins=100) #CUMULATIVE HISTOGRAM DATA
Q = res.lowerlimit + np.linspace(0, res.binsize*res.cumcount.size,res.cumcount.size + 1) #QVALUES TO PLOT

FAP = 1-(res.cumcount/len(Noi.iloc[:,1]))
fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)

k=0
while k<len(snrran):
    snr = snrran[k]
    #DP Calc
    kde = stat.gaussian_kde(op.iloc[int(k*loop):int((k+1)*loop),0]) #CALCULATES A DISTRIBUTION THAT CAN BE PLOT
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
            linestyle = "-",
            label = f'SNR={snr}')
    
    #DP Calc
    kde = stat.gaussian_kde(oph.iloc[int(k*loop):int((k+1)*loop),0]) #CALCULATES A DISTRIBUTION THAT CAN BE PLOT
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
            linestyle = "--")
    
    k=k+1
        

ax.set_xlabel("False Alarm Probability") 
ax.set_ylabel("Detection Probability")
#ax.set_xlim(0,0.01)
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":35})
plt.legend()  
fig.subplots_adjust(top=0.95)
fig.suptitle('')
#plt.savefig(f'ftROCwfund_SNR5-10_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
#plt.savefig('ftROCA_SNR5-9_1000_68.343_0.68.png', bbox_inches='tight')
plt.show()



#%%
#FAP
res = stat.cumfreq(2*Noi.iloc[:,1], numbins=100) #CUMULATIVE HISTOGRAM DATA
Q = res.lowerlimit + np.linspace(0, res.binsize*res.cumcount.size,res.cumcount.size + 1) #QVALUES TO PLOT

res1 = stat.cumfreq(2*Noi1.iloc[:,0], numbins=100) #CUMULATIVE HISTOGRAM DATA
Q1 = res1.lowerlimit + np.linspace(0, res1.binsize*res1.cumcount.size,res1.cumcount.size + 1) #QVALUES TO PLOT

fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)

ax.axhline(y=0.01,
           color="black",
           alpha=0.7,
           linestyle="-",
           linewidth=2,
           marker="None")

ax.semilogy(np.sqrt(Q[:-1]-2), 1-(res.cumcount/len(Noi.iloc[:,1])), color="tab:red", label="2 modes")
ax.semilogy(np.sqrt(Q1[:-1]-1), 1-(res.cumcount/len(Noi1.iloc[:,0])), color="tab:blue", label="1 mode")

ax.set_xlabel("SNR")
#ax.set_xlim(1,17)
ax.set_ylabel('False Alarm Probability')

ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":35})
plt.legend()
plt.savefig(f'ftFAP2l_{loopnoi}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

#%%
#FAP
res = stat.cumfreq(2*Noi.iloc[:,1], numbins=100) #CUMULATIVE HISTOGRAM DATA
Q = res.lowerlimit + np.linspace(0, res.binsize*res.cumcount.size,res.cumcount.size + 1) #QVALUES TO PLOT

res1 = stat.cumfreq(2*Noi1.iloc[:,0], numbins=100) #CUMULATIVE HISTOGRAM DATA
Q1 = res1.lowerlimit + np.linspace(0, res1.binsize*res1.cumcount.size,res1.cumcount.size + 1) #QVALUES TO PLOT

fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)

ax.axhline(y=0.01,
           color="black",
           alpha=0.7,
           linestyle="-",
           linewidth=2,
           marker="None")

ax.semilogy(Q[:-1]/2, 1-(res.cumcount/len(Noi.iloc[:,1])), color="tab:red", label="2 modes")
ax.semilogy(Q1[:-1]/2, 1-(res.cumcount/len(Noi1.iloc[:,0])), color="tab:blue", label="1 mode")

ax.set_xlabel("$Q_{max}$")
ax.set_xlim(1,17)
ax.set_ylabel('False Alarm Probability')

def Q2snr(Q):
    return np.sqrt(2*Q-2)

def snr2q(S):
    return (S*S+2)/2

secax = ax.secondary_xaxis('top', functions=(Q2snr, snr2q))
secax.set_xlabel('SNR')

ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":20})
plt.legend()
#plt.savefig(f'ftFAP2l_{loopnoi}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()
#%%
#Distribution
fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)

ax.hist(Noi.iloc[:,1],
        bins=200,
        #density=True,
        alpha = 0.5,
        color = "red",
        label = "2 modes")

ax.hist(Noi1.iloc[:,0],
        bins=200,
        #density=True,
        alpha = 0.5,
        color = "blue",
        label = "1 mode")

ax.set_xlabel("Q") 
ax.set_ylabel('Probability Density')
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":20})
plt.legend()
#plt.title(f"Mode={modes[0]}{modes[modecase]}, SNR={opin.iloc[j,0]}")
#plt.savefig(f'ftNoiDist_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()
#%%
#ROC
FAP = 1-(res.cumcount/len(Noi.iloc[:,1]))
FAP1 = 1-(res1.cumcount/len(Noi1.iloc[:,0]))
fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)
"""
kde = stat.gaussian_kde(fund.iloc[0:int(loop),1]) #CALCULATES A DISTRIBUTION THAT CAN BE PLOT
line = kde(Q1)

DP = np.array([])
i=len(Q)
while i>0:
    area = 1-sum(np.diff(Q1[:-i])*line[:-i-1])
    DP = np.append(DP, area)
    i=i-1
    

ax.plot(FAP1, 
        DP[1:],
        color = colours[0],
        linestyle = "-",
        label = 'Fundamnetal')
"""
k=0
while k<6:
    snr = 5
    
    #DP Calc
    kde = stat.gaussian_kde(opout[k,0:int(loop),1]) #CALCULATES A DISTRIBUTION THAT CAN BE PLOT
    line = kde(Q)
    
    DP = np.array([])
    i=len(Q)
    while i>0:
        area = 1-sum(np.diff(Q[:-i])*line[:-i-1])
        DP = np.append(DP, area)
        i=i-1
        
    if k<6:
        ax.plot(FAP, 
                DP[1:],
                color = colours[k+1],
                linestyle = "-",
                label = f'modecase={k+1}')
        
        
    else:
        ax.plot(FAP, 
                DP[1:],
                color = colours[k-5],
                linestyle = "-",
                label = f'modecase={k-5}, SNR=5')
        
    k=k+1
"""
kde = stat.gaussian_kde(fund.iloc[loop:int(loop*2),1]) #CALCULATES A DISTRIBUTION THAT CAN BE PLOT
line = kde(Q1)

DP = np.array([])
i=len(Q)
while i>0:
    area = 1-sum(np.diff(Q1[:-i])*line[:-i-1])
    DP = np.append(DP, area)
    i=i-1
    

ax.plot(FAP1, 
        DP[1:],
        color = colours[0],
        linestyle = "--")
"""
k=0
while k<6:
    snr = 10
    
    #DP Calc
    kde = stat.gaussian_kde(opout[k,loop:int(loop*2),1]) #CALCULATES A DISTRIBUTION THAT CAN BE PLOT
    line = kde(Q)
    
    DP = np.array([])
    i=len(Q)
    while i>0:
        area = 1-sum(np.diff(Q[:-i])*line[:-i-1])
        DP = np.append(DP, area)
        i=i-1
        
    if k<6:
        ax.plot(FAP, 
                DP[1:],
                color = colours[k+1],
                linestyle = "--")
                #label = f'modecase={k}')
        
    else:
        ax.plot(FAP, 
                DP[1:],
                color = colours[k-5],
                linestyle = "--")
                #label = f'modecase={k-6}, SNR=10')
        
    k=k+1

ax.set_xlabel("False Alarm Probability") 
ax.set_ylabel("Detection Probability")
#ax.set_xlim(0,0.01)
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":20})
plt.legend()  
fig.subplots_adjust(top=0.95)
fig.suptitle('Standard Amplitude')
#plt.savefig(f'ftROCwfund_SNR5-10_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
#plt.savefig(f'ftROCA_SNR5-10_250_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

#%%
#ROC Table Tests

FAP = 1-(res.cumcount/len(Noi.iloc[:,1]))
k=0
while k<12:
    fig = plt.figure(figsize=(15,10))
    ax = fig.add_subplot(1,1,1)
    
    z=0
    while z<len(snrran):
        snr=snrran[z]
    
        #DP Calc
        kde = stat.gaussian_kde(opout[k,(int(loop)*z):(int(loop)*(z+1)),0]) #CALCULATES A DISTRIBUTION THAT CAN BE PLOT
        line = kde(Q)
        
        DP = np.array([])
        i=len(Q)
        while i>0:
            area = 1-sum(np.diff(Q[:-i])*line[:-i-1])
            DP = np.append(DP, area)
            i=i-1
        
        ax.plot(FAP, 
                DP[1:],
                color = colours[z+1],
                linestyle = "-",
                label = f'SNR={snr}')
            
        z=z+1
    
    plt.hlines(0.7, 0, 0.01, color='black')
    
    ax.set_xlabel("False Alarm Probability") 
    ax.set_ylabel("Detection Probability")
    ax.set_xlim(0,0.01)
    ax.tick_params(direction = "in", length = 7)
    plt.rcParams.update({"font.size":20})
    plt.legend()  
    fig.subplots_adjust(top=0.95)
    fig.suptitle(f'modecase={k}')
    #plt.savefig(f'ftROCwfund_SNR5-10_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    #plt.savefig(f'ftROCA_SNR5-10_250_{Mo}_{aBH}.png', bbox_inches='tight')
    plt.show()
    
    k=k+1
