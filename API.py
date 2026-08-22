listeners = [["testNetworkAgent/Agent.py"], ["testNetworkAgent/Agent.py"], ["testNetworkAgent/Agent.py"], ["testNetworkAgent/Agent.py"], ["testNetworkAgent/Agent.py"]]
if False:
    globalBitFlipPropabuility = 0
    localBitFlipPropabuility = 0
    globalBitRepeatPropabuility = 0
    localBitRepeatPropabuility = 0
    globalBitDropPropabuility = 0
    localBitDropPropabuility = 0
else:
    globalBitFlipPropabuility = 0.01
    localBitFlipPropabuility = 0.001
    globalBitRepeatPropabuility = 0.001
    localBitRepeatPropabuility = 0.0001
    globalBitDropPropabuility = 0.001
    localBitDropPropabuility = 0.0001
import subprocess
import sys
import random
import os
r = lambda x: int(random.random()*x)
def gbap(imp,locInImp):
    return (ord(imp[locInImp//8])>>(7-(locInImp%8)))&1 if locInImp//8 < len(imp) else 0
def enumerateBits(imp,function):
    locInImp = 0      
    while locInImp//8 < len(imp):
        nextbyte = 0
        for i in range(7,-1,-1):
            nextbit = gbap(imp,locInImp) if locInImp//8 < len(imp) else 0/0
            function(nextbit,locInImp)
            locInImp += 1
def bufferToString(buf):
    ans = []
    for p, v in enumerate(buf):
        if p%8 == 0:
            ans.append(0)
        ans[-1] = ans[-1]|(v<<(7-(p%8)))
    return "".join(map(chr,ans))
def bufferToOut(value,location):
    global buffer
    if location > 1 and len(bin(location)) == len(bin(location-1)):
        buffer.append(value)
buffer = []

designatedBuffer = "messageBuffer.txt"
networkLines = [""]*len(listeners)
networkLines[0] = "test"
packetSize = 256

def noise(imp, bitFlipPropabuility, bitRepeatPropabuility, bitDropPropabuility):
    ans = []
    locInImp = 0
    while locInImp//8 < len(imp):
        nextbyte = 0
        for i in range(7,-1,-1):
            nextbit = gbap(imp,locInImp)
            locInImp += 1
            if random.random() < bitFlipPropabuility:
                #print("flip")
                nextbit = 1-nextbit
            if random.random() < bitRepeatPropabuility:
                #print("repeat")
                locInImp -= 1
            if random.random() < bitDropPropabuility:
                #print("drop")
                locInImp += 1
            nextbyte = (nextbyte << 1)|nextbit
            #print("locInImp =",locInImp,"nextbit =",nextbit, "nextbyte =",nextbyte,bin(nextbyte))
        ans.append(chr(nextbyte))
    #print(list(map(lambda x:bin(ord(x)),ans)))
    return "".join(ans)
                
def getNextGobalPacket(networkNumber):
    imp = networkLines[networkNumber]
    if len(imp) < packetSize:
        imp = imp+noise(chr(0)*(packetSize-len(imp)), globalBitFlipPropabuility, globalBitRepeatPropabuility, globalBitDropPropabuility)
    packet = imp[:packetSize]
    remainder = imp[packetSize:]
    networkLines[networkNumber] = remainder
    return packet

while True:
    lineWrights = [[] for _ in range(len(networkLines))]
    for j in range(len(networkLines)):
        inp = getNextGobalPacket(j)
        print(f"line {j} packet =",inp)
        #print("askii values packet =",[ord(i) for i in inp])
        #print()
        for i in listeners[j]:
            tosend = noise(inp, localBitFlipPropabuility, localBitRepeatPropabuility, localBitDropPropabuility)
            tosend = str(j)+"\n"+tosend
            print(f"sending agent {i}", tosend)
            
            #print("askii values tosend =",[ord(i) for i in tosend])
            result = subprocess.run(
                [sys.executable, i],
                input=tosend,
                capture_output=True,
                text=True
            )
            
            try:
                rawOut = result.stdout
                print(f"agent {i} said", rawOut)
                splt = rawOut.split("\n")
                line = int(splt[1])
                rawOut = "\n".join(splt[2:])
                #print("askii values rawOut =",[ord(i) for i in rawOut])
                programOut = noise(rawOut, globalBitFlipPropabuility, globalBitRepeatPropabuility, globalBitDropPropabuility)
                #print(f"programOut =", programOut)
            except Exception as e:
                print(f"oops looks like a program crashed")
                print("Got Error:")
                print(e)
                0/0
            for p, i in enumerate(programOut):
                if len(lineWrights[line]) <= p:
                    lineWrights[line].append(0)
                lineWrights[line][p] = lineWrights[line][p]^ord(i)
        print()
    for j in range(len(networkLines)):
        networkLines[j] = "".join(map(chr,lineWrights[j]))
    print("networkLines =", networkLines)
    print("-"*30)
    if input("would you like to stop the experiment yes = 'yes'") == "yes":
        break
