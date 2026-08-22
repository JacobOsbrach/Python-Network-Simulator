to run just run the python file AIP.py
API.py contains a list called "listeners" on line 1 that is formated as follows:
  an array where:
    at index j there is an array containing:
      strings of all the programs listening on line j
example:
listeners = [["testNetworkAgent/Agent.py"], ["testNetworkAgent/Agent.py"], ["testNetworkAgent/Agent.py"], ["testNetworkAgent/Agent.py"], ["testNetworkAgent/Agent.py"]]
this means on each line there is an instance of "testNetworkAgent/Agent.py" listening on that line
after that there is settings for how much noise you want on the network. 
  this is currently in a if False else block so that if you would like to turn the noise off you just half to switch the False to a True

How input and output to your program works:
all input and output comes from stdin and stdout and are formated as follows:
input:
"""one intager(the line you are reseaving this the packet from)
a new line followed by ~256 bytes(more or less will only happen as a result of localBitRepeatPropabuility and localBitDropPropabuility choising to add or remove bits directly before you get the message)"""
these 256 bytes are the next 256 bytes in the q that is the network line (if less than 256 can be found it will be padded with noisy 0's)
output:
"""one line that is purely for debugging and will be thrown away after being printed to the screen
a new line followed by the network line number as an it for the network line you wish to wright to(please respect an agreed appon network topology i do not enforce writhing to arbitry lines but I will if you start to abuse this)
a new line followed by the bytes you wish to push to the network line"""
notice:
for every input you are receiving/subscribed to you will be called once meaning if you try to wright to the same line each time you will collide with yourelf
also there is no persistance of variables between calls if you wish to pass information from one call to another you must wright it to a file(preferably in your designated AgentSaveData.txt because it is set up in the .gitignore) and retreave it next time
lastly do not wright infinit loops else your program will halt the exection of the entire everything as we can only continue once your program finishes

how noise works:
every time you pass bytes to a network line each bit has a globalBitFlipPropabuility chance to be fliped before being written, a globalBitRepeatPropabuility chance to be written again, and a globalBitDropPropabuility to be skipped
WARNING -> if multiple programs attemp to wright to a line at the same time the outputs will be xored together before being appended to the network line q likely resulting in a uninteligable mess
lastly before receiving any input from the network line each program will get personalized noise using the local variants of all the Propabuility variables from before

