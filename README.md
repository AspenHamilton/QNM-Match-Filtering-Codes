# QNM-Match-Filtering-Codes
The python codes used to validate the Kerr and agnostic method of using the Q-statistic

Simulation.py CODE TO SIMULATE A SIGNAL THEN ANALYSE IT WITH THE Q-STATISTIC
USAGE
python3 Simulation.py  num modecase  numsig modecase  mult

num = NUMBER OF MODES IN FILTER
modecase = CHOOSE SECOND MODE OF FILTER
numsig = NUMBER OF MODES IN SIGNAL
modecasesig = CHOOSE SECOND MODE OF SIGNAL
mult = AMPLITUDE CASE FOR 2 MODE SIGNAL

MODE CHOICE                      
modes = np.array([ [2,2,0], [2,2,1], [2,1,0], [2,0,0], [3,3,0], [3,2,0], [4,4,0] ])
modecase              0        1        2        3        4        5        6

EXAMPLE
python3 Simulation.py  2 5 2 5 0.5
