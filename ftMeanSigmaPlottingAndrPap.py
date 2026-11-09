# -*- coding: utf-8 -*-
"""
Created on Thu Jul 23 14:36:44 2026

@author: Aspen
"""
#A CODE TO PLOT MEANS AND STANDARD DEVIATIONS OF MASS, SPIN, AMPLITUDES, Q, DQ, AND SNR

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from astropy.constants import c, G, M_sun
from omega import w

#EDIT FOR DESIRED FILE
modecase = 1
Mo = 68.343
aBH = 0.68
snrmin = 5
snrmax = 50
mult = 0.5
loop = 250

modes = np.array([ [2,2,0], [2,2,1], [2,1,0], [2,0,0], [3,3,0], [3,2,0], [4,4,0] ])
i=0
om = np.array([])
while i<len(modes):
    om = np.append(om, w(modes[i], aBH))
    i=i+1
f = om.real/(2*np.pi*(Mo*M_sun.value*G.value)/(c.value**3)) #frequency
ta = -(Mo*M_sun.value*G.value)/(c.value**3)/(om.imag) #damping time

f1 = f[0]
ta1 = ta[0]*10**3
f2 = f[modecase]
ta2 = ta[modecase]*10**3
mode = np.array([ modes[0], modes[modecase] ])

#READ IN THE FILES
#opin1 = pd.read_csv(f'ftInput1.0_{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
#opout1 = pd.read_csv(f'ftOutput1.0_{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
#opin = pd.read_csv(f'ftInput0.5_{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
#opout = pd.read_csv(f'ftOutput0.5_{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')

opin1 = pd.read_csv(f'ftInput_New_{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
opout1 = pd.read_csv(f'ftOutput_New_{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
opin = pd.read_csv(f'ftInput_New_half_{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
opout = pd.read_csv(f'ftOutput_New_half_{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')

num=2
dsnrran = opin1.iloc[:,0]

#FINDING MEAN AND STANDARD DEVIATION OF ESTIMATED VALUES
f1Mean1 = np.array([])
f1Sig1 = np.array([])
t1Mean1 = np.array([])
t1Sig1 = np.array([])
f2Mean1 = np.array([])
f2Sig1 = np.array([])
t2Mean1 = np.array([])
t2Sig1 = np.array([])
A11estMean1 = np.array([])
A11estSig1 = np.array([])
A21estMean1 = np.array([])
A21estSig1 = np.array([])
A12estMean1 = np.array([])
A22estMean1 = np.array([])
A12estSig1 = np.array([])
A22estSig1 = np.array([])
SNRMean1 = np.array([])
SNRSig1 = np.array([])
QestMean1 = np.array([])
QestSig1 = np.array([])

f1Mean = np.array([])
f1Sig = np.array([])
t1Mean = np.array([])
t1Sig = np.array([])
f2Mean = np.array([])
f2Sig = np.array([])
t2Mean = np.array([])
t2Sig = np.array([])
A11estMean = np.array([])
A11estSig = np.array([])
A21estMean = np.array([])
A21estSig = np.array([])
A12estMean = np.array([])
A22estMean = np.array([])
A12estSig = np.array([])
A22estSig = np.array([])
SNRMean = np.array([])
SNRSig = np.array([])
QestMean = np.array([])
QestSig = np.array([])

j=0
while j<len(opin1.iloc[:,0]):
    
    snrmean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),0])
    SNRMean = np.append(SNRMean, snrmean)
    snrsig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),0])
    SNRSig = np.append(SNRSig, snrsig)
    
    f1mean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),2])
    f1Mean = np.append(f1Mean, f1mean)
    f1sig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),2])
    f1Sig = np.append(f1Sig, f1sig)
    
    t1mean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),3])
    t1Mean = np.append(t1Mean, t1mean)
    t1sig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),3])
    t1Sig = np.append(t1Sig, t1sig)
    
    f2mean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),4])
    f2Mean = np.append(f2Mean, f2mean)
    f2sig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),4])
    f2Sig = np.append(f2Sig, f2sig)
    
    t2mean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),5])
    t2Mean = np.append(t2Mean, t2mean)
    t2sig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),5])
    t2Sig = np.append(t2Sig, t2sig)
    
    Qmean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),1])
    QestMean = np.append(QestMean, Qmean)
    Qsig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),1])
    QestSig = np.append(QestSig, Qsig)
    
    A11mean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),(6)])
    A11estMean = np.append(A11estMean, A11mean)
    A11sig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),(6)])
    A11estSig = np.append(A11estSig, A11sig)
    
    A21mean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),(8)])
    A21estMean = np.append(A21estMean, A21mean) 
    A21sig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),(8)])
    A21estSig = np.append(A21estSig, A21sig) 
    
    A12mean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),7])
    A12estMean = np.append(A12estMean, A12mean) 
    A12sig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),7])
    A12estSig = np.append(A12estSig, A12sig) 
    
    A22mean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),(9)])
    A22estMean = np.append(A22estMean, A22mean) 
    A22sig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),(9)])
    A22estSig = np.append(A22estSig, A22sig) 
    
    snrmean = np.mean(opout1.iloc[(j*loop):((j*loop)+(loop)),0])
    SNRMean1 = np.append(SNRMean1, snrmean)
    snrsig = np.std(opout1.iloc[(j*loop):((j*loop)+(loop)),0])
    SNRSig1 = np.append(SNRSig1, snrsig)
    
    f1mean = np.mean(opout1.iloc[(j*loop):((j*loop)+(loop)),2])
    f1Mean1 = np.append(f1Mean1, f1mean)
    f1sig = np.std(opout1.iloc[(j*loop):((j*loop)+(loop)),2])
    f1Sig1 = np.append(f1Sig1, f1sig)
    
    t1mean = np.mean(opout1.iloc[(j*loop):((j*loop)+(loop)),3])
    t1Mean1 = np.append(t1Mean1, t1mean)
    t1sig = np.std(opout1.iloc[(j*loop):((j*loop)+(loop)),3])
    t1Sig1 = np.append(t1Sig1, t1sig)
    
    f2mean = np.mean(opout1.iloc[(j*loop):((j*loop)+(loop)),4])
    f2Mean1 = np.append(f2Mean1, f2mean)
    f2sig = np.std(opout1.iloc[(j*loop):((j*loop)+(loop)),4])
    f2Sig1 = np.append(f2Sig1, f2sig)
    
    t2mean = np.mean(opout1.iloc[(j*loop):((j*loop)+(loop)),5])
    t2Mean1 = np.append(t2Mean1, t2mean)
    t2sig = np.std(opout1.iloc[(j*loop):((j*loop)+(loop)),5])
    t2Sig1 = np.append(t2Sig1, t2sig)
    
    Qmean = np.mean(opout1.iloc[(j*loop):((j*loop)+(loop)),1])
    QestMean1 = np.append(QestMean1, Qmean)
    Qsig = np.std(opout1.iloc[(j*loop):((j*loop)+(loop)),1])
    QestSig1 = np.append(QestSig1, Qsig)
    
    A11mean = np.mean(opout1.iloc[(j*loop):((j*loop)+(loop)),(6)])
    A11estMean1 = np.append(A11estMean1, A11mean)
    A11sig = np.std(opout1.iloc[(j*loop):((j*loop)+(loop)),(6)])
    A11estSig1 = np.append(A11estSig1, A11sig)
    
    A21mean = np.mean(opout1.iloc[(j*loop):((j*loop)+(loop)),(8)])
    A21estMean1 = np.append(A21estMean1, A21mean) 
    A21sig = np.std(opout1.iloc[(j*loop):((j*loop)+(loop)),(8)])
    A21estSig1 = np.append(A21estSig1, A21sig) 
    
    A12mean = np.mean(opout1.iloc[(j*loop):((j*loop)+(loop)),7])
    A12estMean1 = np.append(A12estMean1, A12mean) 
    A12sig = np.std(opout1.iloc[(j*loop):((j*loop)+(loop)),7])
    A12estSig1 = np.append(A12estSig1, A12sig) 
    
    A22mean = np.mean(opout1.iloc[(j*loop):((j*loop)+(loop)),(9)])
    A22estMean1 = np.append(A22estMean1, A22mean) 
    A22sig = np.std(opout1.iloc[(j*loop):((j*loop)+(loop)),(9)])
    A22estSig1 = np.append(A22estSig1, A22sig) 

    j=j+1

#PLOTS
"""
fig = plt.figure(figsize=(30,10)) #SNR, QMean, QSig
ax1 = fig.add_subplot(1,3,1)
ax1.errorbar(dsnrran,
            SNRMean1,
            yerr = SNRSig1,
            capsize = 10,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Standard Amplitude")

ax1.errorbar(dsnrran,
            SNRMean,
            yerr = SNRSig,
            capsize = 10,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Amplitude")

ax1.errorbar(dsnrran,
            dsnrran*dsnrran/dsnrran,
            marker = "none",
            markersize = 4,
            color = "orangered",
            linestyle = "-",
            linewidth = 3,
            label = "Desired")
ax1.set_xlabel("Desired SNR")
ax1.set_ylabel("Calculated SNR")
plt.xticks(dsnrran)
ax1.tick_params(direction = "in", length = 7)
plt.legend()
ax2 = fig.add_subplot(1,3,2)

ax2.errorbar(dsnrran,
            QestMean1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Standard Amplitude")

ax2.errorbar(dsnrran,
            QestMean,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Amplitude")

ax2.errorbar(dsnrran,
            0.5*(2*num+(dsnrran)**2),
            marker = "none",
            markersize = 4,
            color = "orangered",
            linestyle = "-",
            linewidth = 3,
            label = "Theoretical")
ax2.set_xlabel("SNR")
ax2.set_ylabel("Q")
plt.xticks(dsnrran)
ax2.tick_params(direction = "in", length = 7)
plt.legend()
ax3 = fig.add_subplot(1,3,3)
ax3.errorbar(dsnrran,
            QestSig1,
            capsize = 10,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Standard Amplitude")

ax3.errorbar(dsnrran,
            QestSig,
            capsize = 10,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Amplitude")

ax3.errorbar(dsnrran,
            np.sqrt(0.5*(2*num+2*(dsnrran)**2)),
            marker = "none",
            markersize = 4,
            color = "blue",
            linestyle = "-",
            linewidth = 3,
            label = "Theoretical")
ax3.set_xlabel("SNR")
ax3.set_ylabel("Q Standard Deviation")
plt.xticks(dsnrran)
ax3.tick_params(direction = "in", length = 7)
plt.legend()
plt.rcParams.update({"font.size":20})
plt.tight_layout()
fig.subplots_adjust(top=0.92)
fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=35)
plt.savefig(f'ftSNRQPap_{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()
"""
fig = plt.figure(figsize=(20,18)) #Frequency
ax1 = fig.add_subplot(2,2,1)
ax1.errorbar(dsnrran,
            f1Mean1,
            capsize = 10,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Amplitude")

ax1.errorbar(dsnrran,
            f1Mean,
            capsize = 10,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Amplitude")

if f1<f2:
    ax1.errorbar(dsnrran,
                f1*dsnrran/dsnrran,
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Actual Value")
if f2<f1:
    ax1.errorbar(dsnrran,
                f2*dsnrran/dsnrran,
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Actual Value")
ax1.set_xlabel("SNR")
ax1.set_ylabel("Frequency 1 (Hz)")
plt.xticks(dsnrran)
ax1.tick_params(direction = "in", length = 7)
plt.legend()
ax2 = fig.add_subplot(2,2,2)
ax2.errorbar(dsnrran,
            f2Mean1,
            capsize = 10,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Amplitude")

ax2.errorbar(dsnrran,
            f2Mean,
            capsize = 10,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Amplitude")

if f1<f2:
    ax2.errorbar(dsnrran,
                f2*dsnrran/dsnrran,
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Actual Value")
if f2<f1:
    ax2.errorbar(dsnrran,
                f1*dsnrran/dsnrran,
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Actual Value")
ax2.set_xlabel("SNR")
ax2.set_ylabel("Frequency 2 (Hz)")
plt.xticks(dsnrran)
ax2.tick_params(direction = "in", length = 7)
plt.legend()
ax3 = fig.add_subplot(2,2,3)
if f1<f2:
    ax3.errorbar(dsnrran,
                opin1.iloc[:,9],
                marker = "none",
                color = "blue",
                linestyle = "-",
                linewidth = 2,
                label = "Equal Fisher")
    
    ax3.errorbar(dsnrran,
                opin.iloc[:,9],
                marker = "none",
                color = "blue",
                linestyle = "--",
                linewidth = 2,
                label = "Half Fisher")
    
if f2<f1:
    ax3.errorbar(dsnrran,
                opin1.iloc[:,11],
                marker = "none",
                color = "blue",
                linestyle = "-",
                linewidth = 2,
                label = "Equal Fisher")  
    
    ax3.errorbar(dsnrran,
                opin.iloc[:,11],
                marker = "none",
                color = "blue",
                linestyle = "--",
                linewidth = 2,
                label = "Half Fisher") 
    
ax3.errorbar(dsnrran,
            f1Sig1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Amplitude")

ax3.errorbar(dsnrran,
            f1Sig,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Amplitude")

ax3.set_xlabel("SNR")
ax3.set_ylabel("Frequency 1 Standard Deviation")
plt.xticks(dsnrran)
ax3.tick_params(direction = "in", length = 7)
plt.legend()
ax4 = fig.add_subplot(2,2,4)
if f1<f2:
    ax4.errorbar(dsnrran,
                opin1.iloc[:,11],
                marker = "none",
                color = "blue",
                linestyle = "-",
                linewidth = 2,
                label = "Equal Fisher")
    
    ax4.errorbar(dsnrran,
                opin.iloc[:,11],
                marker = "none",
                color = "blue",
                linestyle = "--",
                linewidth = 2,
                label = "Half Amp Fisher")
    
if f2<f1:
    ax4.errorbar(dsnrran,
                opin1.iloc[:,9],
                marker = "none",
                color = "blue",
                linestyle = "-",
                linewidth = 2,
                label = "Equal Fisher")
    
    ax4.errorbar(dsnrran,
                opin.iloc[:,9],
                marker = "none",
                color = "blue",
                linestyle = "--",
                linewidth = 2,
                label = "Half Amp Fisher")
    
ax4.errorbar(dsnrran,
            f2Sig1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Amplitude")

ax4.errorbar(dsnrran,
            f2Sig,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Amplitude")

ax4.set_xlabel("SNR")
ax4.set_ylabel("Frequency 2 Standard Deviation")
plt.xticks(dsnrran)
ax4.tick_params(direction = "in", length = 7)
plt.legend()
plt.rcParams.update({"font.size":35})
plt.tight_layout()
fig.subplots_adjust(top=0.94)
fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=40)
plt.savefig(f'ftFreqPap_{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

fig = plt.figure(figsize=(20,18)) #Damping Time
ax1 = fig.add_subplot(2,2,1)
ax1.errorbar(dsnrran,
            t1Mean1,
            capsize = 10,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Amplitude")

ax1.errorbar(dsnrran,
            t1Mean,
            capsize = 10,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Amplitude")

if f1<f2:
    ax1.errorbar(dsnrran,
                ta1*dsnrran/dsnrran,
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Actual Value")
if f2<f1:
    ax1.errorbar(dsnrran,
                ta2*dsnrran/dsnrran,
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Actual Value")
ax1.set_xlabel("SNR")
ax1.set_ylabel("Damping Time 1 (ms)")
plt.xticks(dsnrran)
ax1.tick_params(direction = "in", length = 7)
plt.legend()
ax2 = fig.add_subplot(2,2,2)
ax2.errorbar(dsnrran,
            t2Mean1,
            capsize = 10,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Amplitude")

ax2.errorbar(dsnrran,
            t2Mean,
            capsize = 10,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Amplitude")

if f1<f2:
    ax2.errorbar(dsnrran,
                ta2*dsnrran/dsnrran,
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Actual Value")
if f2<f1:
    ax2.errorbar(dsnrran,
                ta1*dsnrran/dsnrran,
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Actual Value")
ax2.set_xlabel("SNR")
ax2.set_ylabel("Damping Time 2 (ms)")
plt.xticks(dsnrran)
ax2.tick_params(direction = "in", length = 7)
plt.legend()
ax3 = fig.add_subplot(2,2,3)
if f1<f2:
    ax3.errorbar(dsnrran,
                opin1.iloc[:,10],
                marker = "none",
                color = "blue",
                linestyle = "-",
                linewidth = 3,
                label = "Equal Fisher")
    
    ax3.errorbar(dsnrran,
                opin.iloc[:,10],
                marker = "none",
                color = "blue",
                linestyle = "--",
                linewidth = 3,
                label = "Half Fisher")
    
if f2<f1:
    ax3.errorbar(dsnrran,
                opin1.iloc[:,12],
                marker = "none",
                color = "blue",
                linestyle = "-",
                linewidth = 3,
                label = "Standard Fisher")
    
    ax3.errorbar(dsnrran,
                opin.iloc[:,12],
                marker = "none",
                color = "blue",
                linestyle = "--",
                linewidth = 3,
                label = "Half Fisher")
    
ax3.errorbar(dsnrran,
            t1Sig1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Amplitude")

ax3.errorbar(dsnrran,
            t1Sig,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Amplitude")

ax3.set_xlabel("SNR")
ax3.set_ylabel("Damping Time 1 Standard Deviation")
plt.xticks(dsnrran)
ax3.tick_params(direction = "in", length = 7)
plt.legend()
ax4 = fig.add_subplot(2,2,4)
if f1<f2:
    ax4.errorbar(dsnrran,
                opin1.iloc[:,12],
                marker = "none",
                color = "blue",
                linestyle = "-",
                linewidth = 3,
                label = "Equal Fisher")
    
    ax4.errorbar(dsnrran,
                opin.iloc[:,12],
                marker = "none",
                color = "blue",
                linestyle = "--",
                linewidth = 3,
                label = "Half Fisher")
    
if f2<f1:
    ax4.errorbar(dsnrran,
                opin1.iloc[:,10],
                marker = "none",
                color = "blue",
                linestyle = "-",
                linewidth = 3,
                label = "Equal Fisher")
    
    ax4.errorbar(dsnrran,
                opin.iloc[:,10],
                marker = "none",
                color = "blue",
                linestyle = "--",
                linewidth = 3,
                label = "Half Fisher")
    

ax4.errorbar(dsnrran,
            t2Sig1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Amplitude")

ax4.errorbar(dsnrran,
            t2Sig,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Amplitude")

ax4.set_xlabel("SNR")
ax4.set_ylabel("Damping Time 2 Standard Deviation")
plt.xticks(dsnrran)
ax4.tick_params(direction = "in", length = 7)
plt.legend()
plt.rcParams.update({"font.size":35})
plt.tight_layout()
fig.subplots_adjust(top=0.94)
fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=40)
plt.savefig(f'ftDTPap_{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

fig = plt.figure(figsize=(20,18))
ax = fig.add_subplot(2,2,1)
if f1<f2:
    ax.errorbar(dsnrran,
                opin1.iloc[:,1],
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Equal A1 mode 1")
    
    ax.errorbar(dsnrran,
                opin.iloc[:,1],
                marker = "none",
                color = "orangered",
                linestyle = "--",
                linewidth = 3,
                label = "Half A1 mode 1")
    
if f2<f1:
    ax.errorbar(dsnrran,
                opin1.iloc[:,2],
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Equal A1 mode 1")
    
    ax.errorbar(dsnrran,
                opin.iloc[:,2],
                marker = "none",
                color = "orangered",
                linestyle = "--",
                linewidth = 3,
                label = "Half A1 mode 1")
    
ax.errorbar(dsnrran,
            A11estMean1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Estimate")

ax.errorbar(dsnrran,
            A11estMean,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Estimate")

ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,2)
if f1<f2:
    ax.errorbar(dsnrran,
                opin1.iloc[:,3],
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Equal A2 mode 1")
    
    ax.errorbar(dsnrran,
                opin.iloc[:,3],
                marker = "none",
                color = "orangered",
                linestyle = "--",
                linewidth = 3,
                label = "Half A2 mode 1")
    
if f2<f1:
    ax.errorbar(dsnrran,
                opin1.iloc[:,4],
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Equal A2 mode 1")
    
    ax.errorbar(dsnrran,
                opin.iloc[:,4],
                marker = "none",
                color = "orangered",
                linestyle = "--",
                linewidth = 3,
                label = "Half A2 mode 1")
    
ax.errorbar(dsnrran,
            A21estMean1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Estimate")

ax.errorbar(dsnrran,
            A21estMean,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Estimate")

ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,3)
if f1<f2:
    ax.errorbar(dsnrran,
                opin1.iloc[:,2],
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Equal A1 mode 2")
    
    ax.errorbar(dsnrran,
                opin.iloc[:,2],
                marker = "none",
                color = "orangered",
                linestyle = "--",
                linewidth = 3,
                label = "Half A1 mode 2")
    
if f2<f1:
    ax.errorbar(dsnrran,
                opin1.iloc[:,1],
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Equal A1 mode 2")
    
    ax.errorbar(dsnrran,
                opin.iloc[:,1],
                marker = "none",
                color = "orangered",
                linestyle = "--",
                linewidth = 3,
                label = "Half A1 mode 2")
    
ax.errorbar(dsnrran,
            A12estMean1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Estimate")

ax.errorbar(dsnrran,
            A12estMean,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Estimate")

ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,4)
if f1<f2:
    ax.errorbar(dsnrran,
                opin1.iloc[:,4],
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Equal A2 mode 2")
    
    ax.errorbar(dsnrran,
                opin.iloc[:,4],
                marker = "none",
                color = "orangered",
                linestyle = "--",
                linewidth = 3,
                label = "Half A2 mode 2")
    
if f2<f1:
    ax.errorbar(dsnrran,
                opin1.iloc[:,3],
                marker = "none",
                color = "orangered",
                linestyle = "-",
                linewidth = 3,
                label = "Equal A2 mode 2")
    
    ax.errorbar(dsnrran,
                opin.iloc[:,3],
                marker = "none",
                color = "orangered",
                linestyle = "--",
                linewidth = 3,
                label = "Half A2 mode 2")
    
ax.errorbar(dsnrran,
            A22estMean1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Estimate")

ax.errorbar(dsnrran,
            A22estMean,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Estimate")

ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()
plt.rcParams.update({"font.size":35})
plt.tight_layout()
fig.subplots_adjust(top=0.94)
fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=40)
plt.savefig(f'ftAMeanPap_{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

fig = plt.figure(figsize=(20,18))
ax = fig.add_subplot(num,2,1)
ax.errorbar(dsnrran,
            opin1.iloc[:,5],
            marker = "none",
            color = "blue",
            linestyle = "-",
            linewidth = 2,
            label = "A1 mode 1 Fisher")
ax.errorbar(dsnrran,
            A11estSig1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Calculated")

ax.errorbar(dsnrran,
            A11estSig,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Calculated")

ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude Standard Deviation")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,2)
ax.errorbar(dsnrran,
            opin1.iloc[:,7],
            marker = "none",
            color = "blue",
            linestyle = "-",
            linewidth = 2,
            label = "A2 mode 1 Fisher")
ax.errorbar(dsnrran,
            A21estSig1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Calculated")

ax.errorbar(dsnrran,
            A21estSig,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Calculated")

ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude Standard Deviation")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,3)
ax.errorbar(dsnrran,
            opin1.iloc[:,6],
            marker = "none",
            color = "blue",
            linestyle = "-",
            linewidth = 2,
            label = "A1 mode 2 Fisher")
ax.errorbar(dsnrran,
            A12estSig1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Calculated")

ax.errorbar(dsnrran,
            A12estSig,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Calculated")

ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude Standard Deviation")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,4)
ax.errorbar(dsnrran,
            opin1.iloc[:,8],
            marker = "none",
            color = "blue",
            linestyle = "-",
            linewidth = 2,
            label = "A2 mode 2 Fisher")
ax.errorbar(dsnrran,
            A22estSig1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Equal Calculated")

ax.errorbar(dsnrran,
            A22estSig,
            marker = "x",
            markersize = 12,
            color = "black",
            linestyle = "none",
            label = "Half Calculated")

ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude Standard Deviation")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

plt.rcParams.update({"font.size":35})
plt.tight_layout()
fig.subplots_adjust(top=0.93)
fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=40)
plt.savefig(f'ftASigPap_{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()



#%%
fig = plt.figure(figsize=(20,18))
ax = fig.add_subplot(2,2,1)
ax.errorbar(dsnrran,
            opin1.iloc[:,1],
            marker = "none",
            color = "tab:pink",
            linestyle = "-",
            linewidth = 3,
            label = "A1 mode 1 Input")
ax.errorbar(dsnrran,
            A11estMean1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "A1 mode 1 Estimate")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,2)
ax.errorbar(dsnrran,
            opin1.iloc[:,3],
            marker = "none",
            color = "tab:pink",
            linestyle = "-",
            linewidth = 3,
            label = "A2 mode 1 Input")
ax.errorbar(dsnrran,
            A21estMean1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "A2 mode 1 Estimate")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,3)
ax.errorbar(dsnrran,
            opin1.iloc[:,2],
            marker = "none",
            color = "tab:pink",
            linestyle = "-",
            linewidth = 3,
            label = "A1 mode 2 Input")
ax.errorbar(dsnrran,
            A12estMean1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "A1 mode 2 Estimate")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,4)
ax.errorbar(dsnrran,
            opin1.iloc[:,4],
            marker = "none",
            color = "tab:pink",
            linestyle = "-",
            linewidth = 3,
            label = "A2 mode 2 Input")
ax.errorbar(dsnrran,
            A22estMean1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "A2 mode 2 Estimate")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()
plt.rcParams.update({"font.size":20})
plt.tight_layout()
fig.subplots_adjust(top=0.94)
fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=35)
plt.savefig(f'ftAMean1_{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

fig = plt.figure(figsize=(20,18))
ax = fig.add_subplot(2,2,1)
ax.errorbar(dsnrran,
            opin.iloc[:,1],
            marker = "none",
            color = "tab:pink",
            linestyle = "-",
            linewidth = 3,
            label = "A1 mode 1 Input")
ax.errorbar(dsnrran,
            A11estMean,
            marker = "d",
            markersize = 12,
            color = "tab:orange",
            linestyle = "none",
            label = "A1 mode 1 Estimate")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,2)
ax.errorbar(dsnrran,
            opin.iloc[:,3],
            marker = "none",
            color = "tab:pink",
            linestyle = "-",
            linewidth = 3,
            label = "A2 mode 1 Input")
ax.errorbar(dsnrran,
            A21estMean,
            marker = "d",
            markersize = 12,
            color = "tab:orange",
            linestyle = "none",
            label = "A2 mode 1 Estimate")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,3)
ax.errorbar(dsnrran,
            opin.iloc[:,2],
            marker = "none",
            color = "tab:pink",
            linestyle = "-",
            linewidth = 3,
            label = "A1 mode 2 Input")
ax.errorbar(dsnrran,
            A12estMean,
            marker = "d",
            markersize = 12,
            color = "tab:orange",
            linestyle = "none",
            label = "A1 mode 2 Estimate")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,4)
ax.errorbar(dsnrran,
            opin.iloc[:,4],
            marker = "none",
            color = "tab:pink",
            linestyle = "-",
            linewidth = 3,
            label = "A2 mode 2 Input")
ax.errorbar(dsnrran,
            A22estMean,
            marker = "d",
            markersize = 12,
            color = "tab:orange",
            linestyle = "none",
            label = "A2 mode 2 Estimate")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()
plt.rcParams.update({"font.size":20})
plt.tight_layout()
fig.subplots_adjust(top=0.94)
fig.suptitle(f'Half Amplitude, {mode[0]} and {mode[1]}', fontsize=35)
plt.savefig(f'ftAMean0.5_{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

fig = plt.figure(figsize=(20,18))
ax = fig.add_subplot(num,2,1)
ax.errorbar(dsnrran,
            opin1.iloc[:,5],
            marker = "none",
            color = "tab:blue",
            linestyle = "-",
            linewidth = 2,
            label = "A1 mode 1 Fisher")
ax.errorbar(dsnrran,
            A11estSig1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "A1 mode 1 Calculated")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude Standard Deviation")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,2)
ax.errorbar(dsnrran,
            opin1.iloc[:,7],
            marker = "none",
            color = "tab:blue",
            linestyle = "-",
            linewidth = 2,
            label = "A2 mode 1 Fisher")
ax.errorbar(dsnrran,
            A21estSig1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "A2 mode1 Calculated")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude Standard Deviation")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,3)
ax.errorbar(dsnrran,
            opin1.iloc[:,6],
            marker = "none",
            color = "tab:blue",
            linestyle = "-",
            linewidth = 2,
            label = "A1 mode 2 Fisher")
ax.errorbar(dsnrran,
            A12estSig1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "A1 mode 2 Calculated")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude Standard Deviation")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,4)
ax.errorbar(dsnrran,
            opin1.iloc[:,8],
            marker = "none",
            color = "tab:blue",
            linestyle = "-",
            linewidth = 2,
            label = "A2 mode 2 Fisher")
ax.errorbar(dsnrran,
            A22estSig1,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "A2 mode 2 Calculated")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude Standard Deviation")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

plt.rcParams.update({"font.size":20})
plt.tight_layout()
fig.subplots_adjust(top=0.94)
fig.suptitle(f'Standard Amplitude, {mode[0]} and {mode[1]}', fontsize=30)
plt.savefig(f'ftASig1_{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

fig = plt.figure(figsize=(20,18))
ax = fig.add_subplot(num,2,1)
ax.errorbar(dsnrran,
            opin.iloc[:,5],
            marker = "none",
            color = "tab:blue",
            linestyle = "--",
            linewidth = 2,
            label = "A1 mode 1 Fisher")
ax.errorbar(dsnrran,
            A11estSig,
            marker = "d",
            markersize = 12,
            color = "tab:orange",
            linestyle = "none",
            label = "A1 mode 1 Calculated")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude Standard Deviation")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,2)
ax.errorbar(dsnrran,
            opin.iloc[:,7],
            marker = "none",
            color = "tab:blue",
            linestyle = "--",
            linewidth = 2,
            label = "A2 mode 1 Fisher")
ax.errorbar(dsnrran,
            A21estSig,
            marker = "d",
            markersize = 12,
            color = "tab:orange",
            linestyle = "none",
            label = "A2 mode1 Calculated")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude Standard Deviation")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,3)
ax.errorbar(dsnrran,
            opin.iloc[:,6],
            marker = "none",
            color = "tab:blue",
            linestyle = "--",
            linewidth = 2,
            label = "A1 mode 2 Fisher")
ax.errorbar(dsnrran,
            A12estSig,
            marker = "d",
            markersize = 12,
            color = "tab:orange",
            linestyle = "none",
            label = "A1 mode 2 Calculated")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude Standard Deviation")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,4)
ax.errorbar(dsnrran,
            opin.iloc[:,8],
            marker = "none",
            color = "tab:blue",
            linestyle = "--",
            linewidth = 2,
            label = "A2 mode 2 Fisher")
ax.errorbar(dsnrran,
            A22estSig,
            marker = "d",
            markersize = 12,
            color = "tab:orange",
            linestyle = "none",
            label = "A2 mode 2 Calculated")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude Standard Deviation")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

plt.rcParams.update({"font.size":20})
plt.tight_layout()
fig.subplots_adjust(top=0.94)
fig.suptitle(f'Half Amplitude, {mode[0]} and {mode[1]}', fontsize=30)
plt.savefig(f'ftASig0.5_{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()
