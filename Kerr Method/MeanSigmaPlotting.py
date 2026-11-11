# -*- coding: utf-8 -*-
"""
Created on Thu Jul 23 14:36:44 2026

@author: Aspen
"""
#A CODE TO PLOT MEANS AND STANDARD DEVIATIONS OF MASS, SPIN, AMPLITUDES, Q, DQ, AND SNR

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

#EDIT FOR DESIRED FILE
mode = np.array([ [2,2,0], [4,4,0] ]) #of the filter
Mo = 68.343
aBH = 0.68
snrmin = 5
snrmax = 50
loop = 5000


#READ IN THE FILES
opin = pd.read_csv(f'Input_Filter{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')
opout = pd.read_csv(f'Output_Filter{mode[0]}{mode[1]}_{snrmin}-{snrmax}_{loop}_{Mo}_{aBH}.csv')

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
dsnrran = opin.iloc[:,0]

#FINDING MEAN AND STANDARD DEVIATION OF ESTIMATED VALUES
MestMean = np.array([])
MestSig = np.array([])
aestMean = np.array([])
aestSig = np.array([])
A11estMean = np.array([])
A11estSig = np.array([])
A21estMean = np.array([])
A21estSig = np.array([])
if num>1:
    A12estMean = np.array([])
    A22estMean = np.array([])
    A12estSig = np.array([])
    A22estSig = np.array([])
    if num==3:
        A13estMean = np.array([])
        A23estMean = np.array([])
        A13estSig = np.array([])
        A23estSig = np.array([])
DQmaxMean = np.array([])
DQmaxSig = np.array([])
SNRMean = np.array([])
SNRSig = np.array([])
QestMean = np.array([])
QestSig = np.array([])

j=0
while j<len(opin.iloc[:,0]):
    snrmean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),0])
    SNRMean = np.append(SNRMean, snrmean)
    snrsig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),0])
    SNRSig = np.append(SNRSig, snrsig)
    
    Mmean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),1])
    MestMean = np.append(MestMean, Mmean)
    Msig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),1])
    MestSig = np.append(MestSig, Msig)
    
    amean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),2])
    aestMean = np.append(aestMean, amean)
    asig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),2])
    aestSig = np.append(aestSig, asig)
    
    Qmean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),3])
    QestMean = np.append(QestMean, Qmean)
    Qsig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),3])
    QestSig = np.append(QestSig, Qsig)
    
    A11mean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),(6)])
    A11estMean = np.append(A11estMean, A11mean)
    A11sig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),(6)])
    A11estSig = np.append(A11estSig, A11sig)
    
    A21mean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),(6+num)])
    A21estMean = np.append(A21estMean, A21mean) 
    A21sig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),(6+num)])
    A21estSig = np.append(A21estSig, A21sig) 
    
    if num>1:
        A12mean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),7])
        A12estMean = np.append(A12estMean, A12mean) 
        A12sig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),7])
        A12estSig = np.append(A12estSig, A12sig) 
        
        A22mean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),(7+num)])
        A22estMean = np.append(A22estMean, A22mean) 
        A22sig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),(7+num)])
        A22estSig = np.append(A22estSig, A22sig) 
        
        if num==3:
            A13mean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),8])
            A13estMean = np.append(A13estMean, A13mean) 
            A13sig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),8])
            A13estSig = np.append(A13estSig, A13sig)
            
            A23mean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),11])
            A23estMean = np.append(A23estMean, A23mean) 
            A23sig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),11])
            A23estSig = np.append(A23estSig, A23sig) 
    
    DQmaxmean = np.mean(opout.iloc[(j*loop):((j*loop)+(loop)),5])
    DQmaxMean = np.append(DQmaxMean, DQmaxmean)
    DQmaxsig = np.std(opout.iloc[(j*loop):((j*loop)+(loop)),5])
    DQmaxSig = np.append(DQmaxSig, DQmaxsig)
        
    j=j+1

#PLOTS

fig = plt.figure(figsize=(30,10)) #SNR, QMean, QSig
ax1 = fig.add_subplot(1,3,1)
ax1.errorbar(dsnrran,
            SNRMean,
            yerr = SNRSig,
            capsize = 10,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Calculated")
ax1.errorbar(dsnrran,
            dsnrran*dsnrran/dsnrran,
            marker = "none",
            markersize = 4,
            color = "red",
            linestyle = "-",
            label = "Desired")
ax1.set_xlabel("Desired SNR")
ax1.set_ylabel("Calculated SNR")
ax1.set_ylim(0,55)
plt.xticks(dsnrran)
ax1.tick_params(direction = "in", length = 7)
plt.legend()
ax2 = fig.add_subplot(1,3,2)
ax2.errorbar(dsnrran,
            QestMean,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Calculated")
ax2.errorbar(dsnrran,
            0.5*(2*num+(dsnrran)**2),
            marker = "none",
            markersize = 4,
            color = "red",
            linestyle = "-",
            label = "Theoretical")
ax2.set_xlabel("SNR")
ax2.set_ylabel("Q")
ax2.set_ylim(0,1400)
plt.xticks(dsnrran)
ax2.tick_params(direction = "in", length = 7)
plt.legend()
ax3 = fig.add_subplot(1,3,3)
ax3.errorbar(dsnrran,
            QestSig,
            capsize = 10,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Calculated")
ax3.errorbar(dsnrran,
            np.sqrt(0.5*(2*num+2*(dsnrran)**2)),
            marker = "none",
            markersize = 4,
            color = "blue",
            linestyle = "-",
            label = "Theoretical")
ax3.set_xlabel("SNR")
ax3.set_ylabel("Q Standard Deviation")
ax3.set_ylim(0,55)
plt.xticks(dsnrran)
ax3.tick_params(direction = "in", length = 7)
plt.legend()
plt.rcParams.update({"font.size":20})
plt.tight_layout()
fig.subplots_adjust(top=0.92)
if num==1:
    fig.suptitle(f'{mode[0]}', fontsize=35)
    plt.savefig(f'SNRQ_FilSig{mode[0]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==2:
    fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=35)
    if num==signum:
        plt.savefig(f'SNRQ_FilSig{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'SNRQ_Filter{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==3:
    fig.suptitle(f'{mode[0]}, {mode[1]}, and {mode[2]}', fontsize=35)
    if num==signum:
        plt.savefig(f'SNRQ_FilSig{mode[0]}{mode[1]}{mode[2]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'SNRQ_Filter{mode[0]}{mode[1]}{mode[2]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

fig = plt.figure(figsize=(20,18)) #Mass and Spin
ax1 = fig.add_subplot(2,2,1)
ax1.errorbar(dsnrran,
            MestMean,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Estimate")
ax1.errorbar(dsnrran,
            Mo*dsnrran/dsnrran,
            marker = "none",
            color = "red",
            linestyle = "-",
            label = "Actual Value")
ax1.set_xlabel("SNR")
ax1.set_ylabel("Mass (Solar Masses)")
ax1.set_ylim(67,73)
plt.xticks(dsnrran)
ax1.tick_params(direction = "in", length = 7)
plt.legend()
ax2 = fig.add_subplot(2,2,2)
ax2.errorbar(dsnrran,
            aestMean,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Estimate")
ax2.errorbar(dsnrran,
            aBH*dsnrran/dsnrran,
            marker = "none",
            color = "red",
            linestyle = "-",
            label = "Actual Value")
ax2.set_xlabel("SNR")
ax2.set_ylabel("Spin")
ax2.set_ylim(0.55,0.75)
plt.xticks(dsnrran)
plt.yticks(np.arange(0.55,0.8,0.05))
ax2.tick_params(direction = "in", length = 7)
plt.legend()
ax3 = fig.add_subplot(2,2,3)
ax3.errorbar(dsnrran,
            opin.iloc[:,1],
            marker = "none",
            color = "blue",
            linestyle = "-",
            label = "Fisher")
ax3.errorbar(dsnrran,
            MestSig,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Calculated")
ax3.set_xlabel("SNR")
ax3.set_ylabel("Mass Standard Deviation")
plt.xticks(dsnrran)
ax3.tick_params(direction = "in", length = 7)
plt.legend()
ax4 = fig.add_subplot(2,2,4)
ax4.errorbar(dsnrran,
            opin.iloc[:,2],
            marker = "none",
            color = "blue",
            linestyle = "-",
            label = "Fisher")
ax4.errorbar(dsnrran,
            aestSig,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "Calculated")
ax4.set_xlabel("SNR")
ax4.set_ylabel("Spin Sigma")
plt.xticks(dsnrran)
ax4.tick_params(direction = "in", length = 7)
plt.legend()
plt.rcParams.update({"font.size":20})
plt.tight_layout()
fig.subplots_adjust(top=0.94)
if num==1:
    fig.suptitle(f'{mode[0]}', fontsize=35)
    plt.savefig(f'MassSpin_FilSig{mode[0]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==2:
    fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=35)
    if num==signum:
        plt.savefig(f'MassSpin_FilSig{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'MassSpin_Filter{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==3:
    fig.suptitle(f'{mode[0]}, {mode[1]}, and {mode[2]}', fontsize=35)
    if num==signum:
        plt.savefig(f'MassSpin_FilSig{mode[0]}{mode[1]}{mode[2]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'MassSpin_Filter{mode[0]}{mode[1]}{mode[2]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

if num==1:
    fig = plt.figure(figsize=(20,10)) #Amplitude Means
if num==2:
    fig = plt.figure(figsize=(20,18))
if num==3:
    fig = plt.figure(figsize=(20,30))
ax = fig.add_subplot(num,2,1)
ax.errorbar(dsnrran,
            opin.iloc[:,3],
            marker = "none",
            color = "red",
            linestyle = "-",
            label = "A1 mode 1 Input")
ax.errorbar(dsnrran,
            A11estMean,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "A1 mode 1 Estimate")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude")
plt.xticks(dsnrran)
if num==1:
    ax.set_ylim(0,20)
if num==2:
    ax.set_ylim(0,16)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,2)
ax.errorbar(dsnrran,
            opin.iloc[:,3+num],
            marker = "none",
            color = "red",
            linestyle = "-",
            label = "A2 mode 1 Input")
ax.errorbar(dsnrran,
            A21estMean,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "A2 mode 1 Estimate")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude")
if num==1:
    ax.set_ylim(0,20)
if num==2:
    ax.set_ylim(0,16)
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

if num>1:
    ax = fig.add_subplot(num,2,3)
    ax.errorbar(dsnrran,
                opin.iloc[:,4],
                marker = "none",
                color = "red",
                linestyle = "-",
                label = "A1 mode 2 Input")
    ax.errorbar(dsnrran,
                A12estMean,
                marker = "X",
                markersize = 10,
                color = "black",
                linestyle = "none",
                label = "A1 mode 2 Estimate")
    ax.set_xlabel("SNR")
    ax.set_ylabel("Amplitude")
    ax.set_ylim(0,16)
    plt.xticks(dsnrran)
    ax.tick_params(direction = "in", length = 7)
    plt.legend()
    
    ax = fig.add_subplot(num,2,4)
    ax.errorbar(dsnrran,
                opin.iloc[:,4+num],
                marker = "none",
                color = "red",
                linestyle = "-",
                label = "A2 mode 2 Input")
    ax.errorbar(dsnrran[1:],
                A22estMean[1:],
                marker = "X",
                markersize = 10,
                color = "black",
                linestyle = "none",
                label = "A2 mode 2 Estimate")
    ax.set_xlabel("SNR")
    ax.set_ylabel("Amplitude")
    ax.set_ylim(0,16)
    plt.xticks(dsnrran)
    ax.tick_params(direction = "in", length = 7)
    plt.legend()
    
    if num==3:
        ax = fig.add_subplot(num,2,5)
        ax.errorbar(dsnrran,
                    opin.iloc[:,5],
                    marker = "none",
                    color = "red",
                    linestyle = "-",
                    label = "A1 mode 3 Input")
        ax.errorbar(dsnrran,
                    A13estMean,
                    marker = "X",
                    markersize = 10,
                    color = "black",
                    linestyle = "none",
                    label = "A1 mode 3 Estimate")
        ax.set_xlabel("SNR")
        ax.set_ylabel("Amplitude")
        ax.set_ylim(0,16)
        plt.xticks(dsnrran)
        ax.tick_params(direction = "in", length = 7)
        plt.legend()
        
        ax = fig.add_subplot(num,2,6)
        ax.errorbar(dsnrran,
                    opin.iloc[:,8],
                    marker = "none",
                    color = "red",
                    linestyle = "-",
                    label = "A2 mode 3 Input")
        ax.errorbar(dsnrran[1:],
                    A23estMean[1:],
                    marker = "X",
                    markersize = 10,
                    color = "black",
                    linestyle = "none",
                    label = "A2 mode 3 Estimate")
        ax.set_xlabel("SNR")
        ax.set_ylabel("Amplitude")
        ax.set_ylim(0,16)
        plt.xticks(dsnrran)
        ax.tick_params(direction = "in", length = 7)
        plt.legend()
plt.rcParams.update({"font.size":20})
plt.tight_layout()
if num==1:
    fig.subplots_adjust(top=0.9)
    fig.suptitle(f'{mode[0]}', fontsize=35)
    if num==signum:
        plt.savefig(f'AMean_FilSig{mode[0]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'AMean_Filter{mode[0]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==2:
    fig.subplots_adjust(top=0.94)
    fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=35)
    if num==signum:
        plt.savefig(f'AMean_FilSig{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'AMean_Filter{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    
if num==3:
    fig.subplots_adjust(top=0.96)
    fig.suptitle(f'{mode[0]}, {mode[1]}, and {mode[2]}', fontsize=35)
    if num==signum:
        plt.savefig(f'AMean_FilSig{mode[0]}{mode[1]}{mode[2]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')

    else:
        plt.savefig(f'AMean_Filter{mode[0]}{mode[1]}{mode[2]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')

plt.show()

if num==1:
    fig = plt.figure(figsize=(20,10)) #Amplitude Standard Deviation
if num==2:
    fig = plt.figure(figsize=(20,18))
if num==3:
    fig = plt.figure(figsize=(20,30))
ax = fig.add_subplot(num,2,1)
ax.errorbar(dsnrran,
            opin.iloc[:,3+2*num],
            marker = "none",
            color = "blue",
            linestyle = "-",
            label = "A1 mode 1 Fisher")
ax.errorbar(dsnrran,
            A11estSig,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "A1 mode 1 Calculated")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude Standard Deviation")
if num==2:
    if [2] in mode[1] and [1] in mode[1] and [0] in mode[1] or [2] in mode[1] and [2] in mode[1] and [1] in mode[1]:
        ax.set_ylim(0,12)
    else:
        ax.set_ylim(0.4,2)
else:
    ax.set_ylim(0.4,2)
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

ax = fig.add_subplot(num,2,2)
ax.errorbar(dsnrran,
            opin.iloc[:,3+3*num],
            marker = "none",
            color = "blue",
            linestyle = "-",
            label = "A2 mode 1 Fisher")
ax.errorbar(dsnrran,
            A21estSig,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none",
            label = "A2 mode1 Calculated")
ax.set_xlabel("SNR")
ax.set_ylabel("Amplitude Standard Deviation")
if num==2:
    if [2] in mode[1] and [1] in mode[1] and [0] in mode[1] or [2] in mode[1] and [2] in mode[1] and [1] in mode[1]:
        ax.set_ylim(0,12)
    else:
        ax.set_ylim(0.4,2)
else:
    ax.set_ylim(0.4,2)
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()

if num>1:
    ax = fig.add_subplot(num,2,3)
    ax.errorbar(dsnrran,
                opin.iloc[:,4+2*num],
                marker = "none",
                color = "blue",
                linestyle = "-",
                label = "A1 mode 2 Fisher")
    ax.errorbar(dsnrran,
                A12estSig,
                marker = "X",
                markersize = 10,
                color = "black",
                linestyle = "none",
                label = "A1 mode 2 Calculated")
    ax.set_xlabel("SNR")
    ax.set_ylabel("Amplitude Standard Deviation")
    if [2] in mode[1] and [1] in mode[1] and [0] in mode[1] or [2] in mode[1] and [2] in mode[1] and [1] in mode[1]:
        ax.set_ylim(0,12)
    else:
        ax.set_ylim(0.4,2)
    plt.xticks(dsnrran)
    ax.tick_params(direction = "in", length = 7)
    plt.legend()
    
    ax = fig.add_subplot(num,2,4)
    ax.errorbar(dsnrran,
                opin.iloc[:,4+3*num],
                marker = "none",
                color = "blue",
                linestyle = "-",
                label = "A2 mode 2 Fisher")
    ax.errorbar(dsnrran,
                A22estSig,
                marker = "X",
                markersize = 10,
                color = "black",
                linestyle = "none",
                label = "A2 mode 2 Calculated")
    ax.set_xlabel("SNR")
    ax.set_ylabel("Amplitude Standard Deviation")
    if [2] in mode[1] and [1] in mode[1] and [0] in mode[1] or [2] in mode[1] and [2] in mode[1] and [1] in mode[1]:
        ax.set_ylim(0,12)
    else:
        ax.set_ylim(0.4,2)
    plt.xticks(dsnrran)
    ax.tick_params(direction = "in", length = 7)
    plt.legend()
    
    if num==3:
        ax = fig.add_subplot(num,2,5)
        ax.errorbar(dsnrran,
                    opin.iloc[:,11],
                    marker = "none",
                    color = "blue",
                    linestyle = "-",
                    label = "A1 mode 3 Fisher")
        ax.errorbar(dsnrran,
                    A13estSig,
                    marker = "X",
                    markersize = 10,
                    color = "black",
                    linestyle = "none",
                    label = "A1 mode 3 Calculated")
        ax.set_xlabel("SNR")
        ax.set_ylabel("Amplitude Standard Deviation")
        if [2] in mode[1] and [1] in mode[1] and [0] in mode[1] or [2] in mode[1] and [2] in mode[1] and [1] in mode[1]:
            ax.set_ylim(0,12)
        else:
            ax.set_ylim(0.4,2)
        plt.xticks(dsnrran)
        ax.tick_params(direction = "in", length = 7)
        plt.legend()
        
        ax = fig.add_subplot(num,2,6)
        ax.errorbar(dsnrran,
                    opin.iloc[:,14],
                    marker = "none",
                    color = "blue",
                    linestyle = "-",
                    label = "A2 mode 3 Fisher")
        ax.errorbar(dsnrran,
                    A23estSig,
                    marker = "X",
                    markersize = 10,
                    color = "black",
                    linestyle = "none",
                    label = "A2 mode 3 Calculated")
        ax.set_xlabel("SNR")
        ax.set_ylabel("Amplitude Standard Deviation")
        if [2] in mode[1] and [1] in mode[1] and [0] in mode[1] or [2] in mode[1] and [2] in mode[1] and [1] in mode[1]:
            ax.set_ylim(0,12)
        else:
            ax.set_ylim(0.4,2)
        plt.xticks(dsnrran)
        ax.tick_params(direction = "in", length = 7)
        plt.legend()
plt.rcParams.update({"font.size":20})
plt.tight_layout()
if num==1:
    fig.subplots_adjust(top=0.91)
    fig.suptitle(f'{mode[0]}', fontsize=30)
    if num==signum:
        plt.savefig(f'ASig_FilSig{mode[0]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'ASig_Filter{mode[0]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==2:
    fig.subplots_adjust(top=0.94)
    fig.suptitle(f'{mode[0]} and {mode[1]}', fontsize=30)
    if num==signum:
        plt.savefig(f'ASig_FilSig{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'ASig_Filter{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==3:
    fig.subplots_adjust(top=0.96)
    fig.suptitle(f'{mode[0]}, {mode[1]}, and {mode[2]}', fontsize=30)
    if num==signum:
        plt.savefig(f'ASig_FilSig{mode[0]}{mode[1]}{mode[2]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'ASig_Filter{mode[0]}{mode[1]}{mode[2]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

fig = plt.figure(figsize=(20,10)) #DQ
ax = fig.add_subplot(1,2,1)
ax.errorbar(dsnrran,
            DQmaxMean,
            yerr = DQmaxSig,
            capsize = 10,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none")
ax.set_xlabel("SNR")
ax.set_ylabel("Mean DQ")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()
ax = fig.add_subplot(1,2,2)
ax.errorbar(dsnrran,
            DQmaxSig,
            capsize = 10,
            marker = "X",
            markersize = 10,
            color = "black",
            linestyle = "none")
ax.set_xlabel("SNR")
ax.set_ylabel("DQ Standard Deviatiion")
plt.xticks(dsnrran)
ax.tick_params(direction = "in", length = 7)
plt.legend()
plt.rcParams.update({"font.size":20})
plt.tight_layout()
fig.subplots_adjust(top=0.94)
if num==1:
    fig.suptitle(f'DQ {mode[0]}')
    if num==signum:
        plt.savefig(f'DQ_FilSig{mode[0]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'DQ_Filter{mode[0]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==2:
    fig.suptitle(f'DQ {mode[0]} and {mode[1]}')
    if num==signum:
        plt.savefig(f'DQ_FilSig{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'DQ_Filter{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
if num==3:
    fig.suptitle(f'DQ {mode[0]}, {mode[1]}, and {mode[2]}')
    if num==signum:
        plt.savefig(f'DQ_FilSig{mode[0]}{mode[1]}{mode[2]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
    else:
        plt.savefig(f'DQ_Filter{mode[0]}{mode[1]}{mode[2]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.png', bbox_inches='tight')
plt.show()

#%% To Save this data as csv file

calcout = np.zeros((len(MestMean),10+4*num))
calcout[:,0] = SNRMean
calcout[:,1] = SNRSig
calcout[:,2] = QestMean
calcout[:,3] = QestSig
calcout[:,4] = DQmaxMean
calcout[:,5] = DQmaxSig
calcout[:,6] = MestMean
calcout[:,7] = MestSig
calcout[:,8] = aestMean
calcout[:,9] = aestSig
calcout[:,10] = A11estMean
calcout[:,11] = A11estSig
calcout[:,10+2*num] = A21estMean
calcout[:,11+2*num] = A21estSig
if num>1:
    calcout[:,12] = A12estMean
    calcout[:,13] = A12estSig
    calcout[:,12+2*num] = A22estMean
    calcout[:,13+2*num] = A22estSig
    if num==3:
        calcout[:,14] = A13estMean
        calcout[:,15] = A13estSig
        calcout[:,20] = A23estMean
        calcout[:,21] = A23estSig

if num==1:
    header = 'SNRestMean, SNRestSig, QestMean, QestSig, DQMean, DQSig, MestMean, MestSig, aestMean, aestSig, A1estMean, A1estSig, A2estMean, A2estSig'
    if num==signum:
        np.savetxt(f'CalcOut_FilSig{mode[0]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.csv', calcout, delimiter=',', header=header, comments='')    
    else:
        np.savetxt(f'CalcOut_Filter{mode[0]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.csv', calcout, delimiter=',', header=header, comments='')    
if num==2:
    header = 'SNRestMean, SNRestSig, QestMean, QestSig, DQMean, DQSig, MestMean, MestSig, aestMean, aestSig, A11estMean, A11estSig, A12estMean, A12estSig, A21estMean, A21estSig, A22estMean, A22estSig'
    if num==signum:
        np.savetxt(f'CalcOut_FilSig{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.csv', calcout, delimiter=',', header=header, comments='')
    else:
        np.savetxt(f'CalcOut_Filter{mode[0]}{mode[1]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.csv', calcout, delimiter=',', header=header, comments='')
if num==3:
    header = 'SNRestMean, SNRestSig, QestMean, QestSig, DQMean, DQSig, MestMean, MestSig, aestMean, aestSig, A11estMean, A11estSig, A12estMean, A12estSig, A13estMean, A13estSig, A21estMean, A21estSig, A22estMean, A22estSig, A23estMean, A23estSig'
    if num==signum:
        np.savetxt(f'CalcOut_FilSig{mode[0]}{mode[1]}{mode[2]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.csv', calcout, delimiter=',', header=header, comments='')
    else:
        np.savetxt(f'CalcOut_Filter{mode[0]}{mode[1]}{mode[2]}_{np.min(dsnrran)}-{np.max(dsnrran)}_{loop}_{Mo}_{aBH}.csv', calcout, delimiter=',', header=header, comments='')
 
