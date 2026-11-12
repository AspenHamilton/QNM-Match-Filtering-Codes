# QNM-Match-Filtering-Codes
The python codes used to validate the Kerr and agnostic method of using the Q- and D-statistic

### Modules
omega.py - A module that calculates the components of a ringdown signal and a range of frequencies and damping times depending on the modes and a range of remnant black holes parameters. 

MN.py - A module that calculates the Q statistic for up to 3 modes across a range of masses and spins. It also calculates the Q statistic for only the fundamental mode with a given mass and spin. Finally, it calculates the matricies N and M for a given mass and spin.

QftNewTest.py - A module to calculate the Q statistic using the agnostic method across a range of frequencies and damping times when assuming 1-3 modes to be present. Also calculates matricies N and M for given frequencies and damping times.

Fisher.py - A module that calculates the SNR of a signal and the standard deviations of the estimators for both the Kerr and agnostic method, using the Fisher matrix

Amp_Spec.py - A modules to calculate the amplitude spectrum of data and give the peaks of the spectrum.

### Simulation codes
#### Kerr Method:

Simulation.py - A code to simulate a signal with gaussian noise and analyse it using the Q and D statistics with the Kerr method over a range of SNRs.

NoiseSimulation.py - A code to analyse Gaussian noise with the Q and D statistic using the Kerr method.

#### Agnostic Method:

ftSimulation.py - A code to simulate a signal with gaussian noise and analyse it using the Q statistic with the agnostic method over a range of SNRs.

ftNoise.py - A code to analyse gaussian noise with the Q statistic using the agnostic method.

ftDQTesting.py - A code to simulate a signal in gaussian noise and analyse it using the D statistic at a range of SNRs

### Plotting codes
#### Kerr Method:

MeanSigmaPlotting.py - A code to plot the mean and standard deviation of parameter estimates from simulations using the Kerr method over different SNRs. Mass, spin, amplitudes, and Q values are plot.

FAPROCplotting.py - A code to plot the false alarm probability and reciever operating characteristic for the Q statistic using the Kerr method. Plots one case at a time.

FAP1graph.py - A code to plot the false alarm probability of the Q statistic using the Kerr method with all mode cases on one plot.

ROCcombine.py - A code to plot the reciever operating characteristic of the Q statistic using the Kerr method for a range of SNRs at two different noise search ranges.

DQFAPROCplotting.py - A code to plot the false alarm probability and reciever operating characteristic of the D statistic using the Kerr method. This code plots only one mode case at a time.

#### Agnostic Method:

ftMeanSigmaPlotting.py - A code to plot the mean and standard deviation of parameter estimates from simulations using the agnostic method over different SNRs. Frequencies, damping times, amplitudes, and Q values are plot.

ftROCFAP.py - A code to plot the false alarm probability and reviever operating characteristic for the Q statistic using the agnostic method. Uses two amplitude cases and 7 mode cases.

ftDQplotting.py - A code to plot the false alarm probability and reciever operating characteristic of the D statsistic using the agnostic method.

### Modes to be chosen from:
[2 2 0], [2 2 1], [2 1 0], [2 0 0], [3 3 0], [3 2 0], [4 4 0]

Corresponds to modecases of (0, 1, 2, 3, 4, 5, 6)


