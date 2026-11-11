# -*- coding: utf-8 -*-
"""
Created on Wed Jul 22 10:30:05 2026

@author: Aspen
"""
## PLOTTING FAP FOR Q FOR ALL MODES ON ONE PLOT
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as stat
""" ## SEARCH RANGE 40-100M AND 0-1a
op0 = pd.read_csv('NoiseOutput_68.343_0.68_[2 2 0].csv')
op1 = pd.read_csv('NoiseOutput_68.343_0.68_[2 2 0]_[2 2 1].csv')
op2 = pd.read_csv('NoiseOutput_68.343_0.68_[2 2 0]_[2 1 0].csv')
op3 = pd.read_csv('NoiseOutput_68.343_0.68_[2 2 0]_[2 0 0].csv')
op4 = pd.read_csv('NoiseOutput_68.343_0.68_[2 2 0]_[3 3 0].csv')
op5 = pd.read_csv('NoiseOutput_68.343_0.68_[2 2 0]_[3 2 0].csv')
op6 = pd.read_csv('NoiseOutput_68.343_0.68_[2 2 0]_[4 4 0].csv')
op7 = pd.read_csv('NoiseOutput_40-100_0-1_[2 2 0]_[3 3 0]_[4 4 0].csv')
""" ## SEARCH RANGE 60-80M AND 0.5-0.8a
op0 = pd.read_csv('NoiseOutput_60-80_0.5-0.8_[2 2 0].csv')
op1 = pd.read_csv('NoiseOutput_60-80_0.5-0.8_[2 2 0]_[2 2 1].csv')
op2 = pd.read_csv('NoiseOutput_60-80_0.5-0.8_[2 2 0]_[2 1 0].csv')
op3 = pd.read_csv('NoiseOutput_60-80_0.5-0.8_[2 2 0]_[2 0 0].csv')
op4 = pd.read_csv('NoiseOutput_60-80_0.5-0.8_[2 2 0]_[3 3 0].csv')
op5 = pd.read_csv('NoiseOutput_60-80_0.5-0.8_[2 2 0]_[3 2 0].csv')
op6 = pd.read_csv('NoiseOutput_60-80_0.5-0.8_[2 2 0]_[4 4 0].csv')

def res(op):
    resnum = stat.cumfreq(2*op.iloc[:,3], numbins=100) #CUMULATIVE HISTOGRAM DATA
    return resnum
def Q(resnum):
    Qnum = resnum.lowerlimit + np.linspace(0, resnum.binsize*resnum.cumcount.size,resnum.cumcount.size + 1) #QVALUES TO PLOT
    return Qnum

colours = np.array(['tab:orange','tab:blue','tab:green','tab:pink','tab:red','tab:purple','tab:brown','tab:olive','tab:gray','tab:cyan'])

fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)

ax.semilogy(np.sqrt(Q(res(op0))[:-1]-1), 
            1-(res(op0).cumcount/len(op0.iloc[:,3])), 
            color=colours[0],
            linestyle = "-",
            #linewidth = 2.5,
            label = "[2 2 0]")

ax.semilogy(np.sqrt(Q(res(op1))[:-1]-2), 
            1-(res(op1).cumcount/len(op1.iloc[:,3])), 
            color=colours[1],
            linestyle = "-",
            #linewidth = 2.5,
            label = "[2 2 0][2 2 1]")

ax.semilogy(np.sqrt(Q(res(op2))[:-1]-2), 
            1-(res(op2).cumcount/len(op2.iloc[:,3])), 
            color=colours[2],
            linestyle = "-",
           # linewidth = 2.5,
            label = "[2 2 0][2 1 0]")

ax.semilogy(np.sqrt(Q(res(op3))[:-1]-2), 
            1-(res(op3).cumcount/len(op3.iloc[:,3])), 
            color=colours[3],
            linestyle = "-",
            #linewidth = 2.5,
            label = "[2 2 0][2 0 0]")

ax.semilogy(np.sqrt(Q(res(op4))[:-1]-2), 
            1-(res(op4).cumcount/len(op4.iloc[:,3])), 
            color=colours[4],
            linestyle = "-",
            #linewidth = 2.5,
            label = "[2 2 0][3 3 0]")

ax.semilogy(np.sqrt(Q(res(op5))[:-1]-2), 
            1-(res(op5).cumcount/len(op5.iloc[:,3])), 
            color=colours[5],
            linestyle = "-",
            #linewidth = 2.5,
            label = "[2 2 0][3 2 0]")

ax.semilogy(np.sqrt(Q(res(op6))[:-1]-2), 
            1-(res(op6).cumcount/len(op6.iloc[:,3])), 
            color=colours[6],
            linestyle = "-",
            #linewidth = 2.5,
            label = "[2 2 0][4 4 0]")
"""
ax.semilogy(np.sqrt(Q(res(op7))[:-1]-2), 
            1-(res(op7).cumcount/len(op7.iloc[:,3])), 
            color=colours[7],
            linestyle = "-",
            #linewidth = 2.5,
            label = "[2 2 0][3 3 0][4 4 0]")
"""
ax.plot(np.sqrt(Q(res(op6))[:-1]-2),
        0.01*np.sqrt(Q(res(op6))[:-1]-2)/np.sqrt(Q(res(op6))[:-1]-2),
        color="black",
        linestyle="-",
        #linewidth = 2.5,
        label = "1%")

ax.set_xlabel("SNR") #GRAPH FORMATTING
ax.set_ylabel('False Alarm Probability')
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":35})
#plt.legend(bbox_to_anchor = (1,1))
plt.show()
"""
fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)

ax.semilogy(Q(res(op0))[:-1]/2, 
            1-(res(op0).cumcount/len(op0.iloc[:,3])), 
            color="orangered",
            linestyle = "-",
            label = "[2 2 0]")

ax.semilogy(Q(res(op1))[:-1]/2, 
            1-(res(op1).cumcount/len(op1.iloc[:,3])), 
            color="blue",
            linestyle = "-.",
            label = "[2 2 0] [2 2 1]")

ax.semilogy(Q(res(op2))[:-1]/2, 
            1-(res(op2).cumcount/len(op2.iloc[:,3])), 
            color="darkturquoise",
            linestyle = "--",
            label = "[2 2 0] [2 1 0]")

ax.semilogy(Q(res(op3))[:-1]/2, 
            1-(res(op3).cumcount/len(op3.iloc[:,3])), 
            color="orange",
            linestyle = "-",
            label = "[2 2 0] [2 0 0]")

ax.semilogy(Q(res(op4))[:-1]/2, 
            1-(res(op4).cumcount/len(op4.iloc[:,3])), 
            color="black",
            linestyle = ":",
            label = "[2 2 0] [3 3 0]")

ax.semilogy(Q(res(op5))[:-1]/2, 
            1-(res(op5).cumcount/len(op5.iloc[:,3])), 
            color="darkmagenta",
            linestyle = "-.",
            label = "[2 2 0] [3 2 0]")

ax.semilogy(Q(res(op6))[:-1]/2, 
            1-(res(op6).cumcount/len(op6.iloc[:,3])), 
            color="gold",
            linestyle = "--",
            label = "[2 2 0] [4 4 0]")

ax.semilogy(Q(res(op7))[:-1]/2, 
            1-(res(op7).cumcount/len(op7.iloc[:,3])), 
            color="mediumorchid",
            linestyle = ":",
            label = "[2 2 0] [3 3 0] [4 4 0]")

ax.plot(Q(res(op7))[:-1]/2,
        0.01*(Q(res(op7))[:-1])/(Q(res(op7))[:-1]),
        color="black",
        linestyle="-",
        label = "1%")

ax.set_xlabel("$Q_{max}$") #GRAPH FORMATTING
ax.set_ylabel('False Alarm Probability')
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":20})
plt.legend(bbox_to_anchor = (1,1))
plt.show()
"""
"""
i=0 #CALCULATES THE Q VALUE WHERE ABOUT 1% OF VALUES HAVE BEEN DISCARDED
FAP = 1 
while FAP>0.01:
    i=i+1
    FAP = 1-(res(op6).cumcount[i]/len(op6.iloc[:,3]))
FAP1 = 1-(res(op6).cumcount[i-1]/len(op6.iloc[:,3]))
Qt = Q(res(op6))[i]/2
Qt1 = Q(res(op6))[i-1]/2

print(FAP)
print(Qt) 
print(FAP1)
print(Qt1)
"""

#%%

op0 = pd.read_csv('NoiseOutput_68.343_0.68_[2 2 0].csv')
op1 = pd.read_csv('NoiseOutput_68.343_0.68_[2 2 0]_[2 2 1].csv')
op2 = pd.read_csv('NoiseOutput_68.343_0.68_[2 2 0]_[2 1 0].csv')
op3 = pd.read_csv('NoiseOutput_68.343_0.68_[2 2 0]_[2 0 0].csv')
op4 = pd.read_csv('NoiseOutput_68.343_0.68_[2 2 0]_[3 3 0].csv')
op5 = pd.read_csv('NoiseOutput_68.343_0.68_[2 2 0]_[3 2 0].csv')
op6 = pd.read_csv('NoiseOutput_68.343_0.68_[2 2 0]_[4 4 0].csv')
op7 = pd.read_csv('NoiseOutput_40-100_0-1_[2 2 0]_[3 3 0]_[4 4 0].csv')
"""
op0 = pd.read_csv('NoiseOutput_60-80_0.5-0.8_[2 2 0].csv')
op1 = pd.read_csv('NoiseOutput_60-80_0.5-0.8_[2 2 0]_[2 2 1].csv')
op2 = pd.read_csv('NoiseOutput_60-80_0.5-0.8_[2 2 0]_[2 1 0].csv')
op3 = pd.read_csv('NoiseOutput_60-80_0.5-0.8_[2 2 0]_[2 0 0].csv')
op4 = pd.read_csv('NoiseOutput_60-80_0.5-0.8_[2 2 0]_[3 3 0].csv')
op5 = pd.read_csv('NoiseOutput_60-80_0.5-0.8_[2 2 0]_[3 2 0].csv')
op6 = pd.read_csv('NoiseOutput_60-80_0.5-0.8_[2 2 0]_[4 4 0].csv')
"""
def res(op):
    resnum = stat.cumfreq(2*op.iloc[:,3], numbins=100) #CUMULATIVE HISTOGRAM DATA
    return resnum
def Q(resnum):
    Qnum = resnum.lowerlimit + np.linspace(0, resnum.binsize*resnum.cumcount.size,resnum.cumcount.size + 1) #QVALUES TO PLOT
    return Qnum

#op0
num=1
FAP = (1-(res(op0).cumcount/len(op0.iloc[:,3])))[8:]
snr = np.sqrt(Q(res(op0))[8:-1]-num)
logFAP = np.log10(FAP) 
plotsnr0 = snr
plotsnr0 = np.append(plotsnr0, np.arange(np.max(snr)+0.1, 10, 0.1))
loggrad = np.gradient(logFAP,snr)
newgrad = np.sum(loggrad[37:50])/len(loggrad[37:50])
k=37
toplot = logFAP[:k]
while k<len(plotsnr0):
    new = ((plotsnr0[k]-plotsnr0[k-1])*newgrad)+toplot[k-1]
    toplot = np.append(toplot, new)
    k=k+1
newFAP0 = 10**(toplot) 

#op1
num=2
FAP = (1-(res(op1).cumcount/len(op1.iloc[:,3])))[8:]
snr = np.sqrt(Q(res(op1))[8:-1]-num)
logFAP = np.log10(FAP) 
plotsnr1 = snr
plotsnr1 = np.append(plotsnr1, np.arange(np.max(snr)+0.1, 10, 0.1))
loggrad = np.gradient(logFAP,snr)
newgrad = np.sum(loggrad[37:50])/len(loggrad[37:50])
k=37
toplot = logFAP[:k]
while k<len(plotsnr1):
    new = ((plotsnr1[k]-plotsnr1[k-1])*newgrad)+toplot[k-1]
    toplot = np.append(toplot, new)
    k=k+1
newFAP1 = 10**(toplot)

#op2
num=2
FAP = (1-(res(op2).cumcount/len(op2.iloc[:,3])))[8:]
snr = np.sqrt(Q(res(op2))[8:-1]-num)
logFAP = np.log10(FAP) 
plotsnr2 = snr
plotsnr2 = np.append(plotsnr2, np.arange(np.max(snr)+0.1, 10, 0.1))
loggrad = np.gradient(logFAP,snr)
newgrad = np.sum(loggrad[37:50])/len(loggrad[37:50])
k=37
toplot = logFAP[:k]
while k<len(plotsnr2):
    new = ((plotsnr2[k]-plotsnr2[k-1])*newgrad)+toplot[k-1]
    toplot = np.append(toplot, new)
    k=k+1
newFAP2 = 10**(toplot)

#op3
num=2
FAP = (1-(res(op3).cumcount/len(op3.iloc[:,3])))[8:]
snr = np.sqrt(Q(res(op2))[8:-1]-num)
logFAP = np.log10(FAP) 
plotsnr3 = snr
plotsnr3 = np.append(plotsnr3, np.arange(np.max(snr)+0.1, 10, 0.1))
loggrad = np.gradient(logFAP,snr)
newgrad = np.sum(loggrad[37:50])/len(loggrad[37:50])
k=37
toplot = logFAP[:k]
while k<len(plotsnr3):
    new = ((plotsnr3[k]-plotsnr3[k-1])*newgrad)+toplot[k-1]
    toplot = np.append(toplot, new)
    k=k+1
newFAP3 = 10**(toplot)

#op4
num=2
FAP = (1-(res(op4).cumcount/len(op4.iloc[:,3])))[8:]
snr = np.sqrt(Q(res(op2))[8:-1]-num)
logFAP = np.log10(FAP) 
plotsnr4 = snr
plotsnr4 = np.append(plotsnr4, np.arange(np.max(snr)+0.1, 10, 0.1))
loggrad = np.gradient(logFAP,snr)
newgrad = np.sum(loggrad[37:50])/len(loggrad[37:50])
k=37
toplot = logFAP[:k]
while k<len(plotsnr4):
    new = ((plotsnr4[k]-plotsnr4[k-1])*newgrad)+toplot[k-1]
    toplot = np.append(toplot, new)
    k=k+1
newFAP4 = 10**(toplot)

#op5
num=2
FAP = (1-(res(op5).cumcount/len(op5.iloc[:,3])))[8:]
snr = np.sqrt(Q(res(op5))[8:-1]-num)
logFAP = np.log10(FAP) 
plotsnr5 = snr
plotsnr5 = np.append(plotsnr5, np.arange(np.max(snr)+0.1, 10, 0.1))
loggrad = np.gradient(logFAP,snr)
newgrad = np.sum(loggrad[37:50])/len(loggrad[37:50])
k=37
toplot = logFAP[:k]
while k<len(plotsnr5):
    new = ((plotsnr5[k]-plotsnr5[k-1])*newgrad)+toplot[k-1]
    toplot = np.append(toplot, new)
    k=k+1
newFAP5 = 10**(toplot)

#op6
num=2
FAP = (1-(res(op6).cumcount/len(op6.iloc[:,3])))[8:]
snr = np.sqrt(Q(res(op6))[8:-1]-num)
logFAP = np.log10(FAP) 
plotsnr6 = snr
plotsnr6 = np.append(plotsnr6, np.arange(np.max(snr)+0.1, 10, 0.1))
loggrad = np.gradient(logFAP,snr)
newgrad = np.sum(loggrad[37:50])/len(loggrad[37:50])
k=37
toplot = logFAP[:k]
while k<len(plotsnr6):
    new = ((plotsnr6[k]-plotsnr6[k-1])*newgrad)+toplot[k-1]
    toplot = np.append(toplot, new)
    k=k+1
newFAP6 = 10**(toplot)

#op7
num=3
FAP = (1-(res(op7).cumcount/len(op7.iloc[:,3])))[5:]
snr = np.sqrt(Q(res(op7))[5:-1]-num)
logFAP = np.log10(FAP) 
plotsnr7 = snr
plotsnr7 = np.append(plotsnr7, np.arange(np.max(snr)+0.1, 10, 0.1))
loggrad = np.gradient(logFAP,snr)
newgrad = np.sum(loggrad[37:50])/len(loggrad[37:50])
k=37
toplot = logFAP[:k]
while k<len(plotsnr7):
    new = ((plotsnr7[k]-plotsnr7[k-1])*newgrad)+toplot[k-1]
    toplot = np.append(toplot, new)
    k=k+1
newFAP7 = 10**(toplot)

fig = plt.figure(figsize=(15,10))
ax = fig.add_subplot(1,1,1)

ax.semilogy(plotsnr0, 
            newFAP0, 
            color="orangered",
            linestyle = "-",
            label = "[2 2 0]")

ax.semilogy(plotsnr1, 
            newFAP1,
            color="blue",
            linestyle = "-.",
            label = "[2 2 0] [2 2 1]")

ax.semilogy(plotsnr2, 
            newFAP2, 
            color="darkturquoise",
            linestyle = "--",
            label = "[2 2 0] [2 1 0]")

ax.semilogy(plotsnr3, 
            newFAP3, 
            color="orange",
            linestyle = "-",
            label = "[2 2 0] [2 0 0]")

ax.semilogy(plotsnr4, 
            newFAP4,
            color="black",
            linestyle = ":",
            label = "[2 2 0] [3 3 0]")

ax.semilogy(plotsnr5, 
            newFAP5,
            color="darkmagenta",
            linestyle = "-.",
            label = "[2 2 0] [3 2 0]")

ax.semilogy(plotsnr6, 
            newFAP6, 
            color="gold",
            linestyle = "--",
            label = "[2 2 0] [4 4 0]")

ax.semilogy(plotsnr7, 
            newFAP7,
            color="mediumorchid",
            linestyle = ":",
            label = "[2 2 0] [3 3 0] [4 4 0]")

ax.plot(plotsnr7,
        0.01*plotsnr7/plotsnr7,
        color="black",
        linestyle="-",
        label = "1%")

ax.set_xlabel("SNR") #GRAPH FORMATTING
ax.set_ylabel('False Alarm Probability')
ax.tick_params(direction = "in", length = 7)
plt.rcParams.update({"font.size":20})
#plt.legend(bbox_to_anchor = (1,1))
plt.show()
