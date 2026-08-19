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

programsInList = ["Agent1/Agent.py"]
designatedBuffer = "messageBuffer.txt"
packetSize = 6#256
if True:
    globalBitFlipPropabuility = 0.01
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

def noise(imp, bitFlipPropabuility, bitRepeatPropabuility, bitDropPropabuility):
    ans = []
    locInImp = 0
    while locInImp//8 < len(imp):
        nextbyte = 0
        for i in range(7,-1,-1):
            nextbit = gbap(imp,locInImp)
            locInImp += 1
            if random.random() < bitFlipPropabuility:
                print("flip")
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
                
def getNextGobalPacket():
    with open(designatedBuffer, "r", encoding="utf-8") as file:
        imp = file.read()
    if len(imp) < packetSize:
        imp = imp+noise(chr(0)*(packetSize-len(imp)), globalBitFlipPropabuility, globalBitRepeatPropabuility, globalBitDropPropabuility)
    packet = imp[:packetSize]
    remainder = imp[packetSize:]
    with open(designatedBuffer, "w", encoding="utf-8") as file:
        file.write(remainder)
    return packet

while True:
    inp = getNextGobalPacket()
    nextGlobalPacket = []
    print("packet =",inp)
    #print("askii values packet =",[ord(i) for i in inp])
    #print()
    for i in programsInList:
        tosend = noise(inp, localBitFlipPropabuility, localBitRepeatPropabuility, localBitDropPropabuility)
        print(f"sending agent {i}", tosend)
        
        buffer = []
        enumerateBits(tosend,bufferToOut)
        print(buffer)
        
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
        
            buffer = []
            enumerateBits(rawOut,bufferToOut)
            print(buffer)
        
            #print("askii values rawOut =",[ord(i) for i in rawOut])
            programOut = noise(rawOut, globalBitFlipPropabuility, globalBitRepeatPropabuility, globalBitDropPropabuility)
        except Exception as e:
            print(f"oops looks like a program crashed")
            print("Got Error:")
            print(e)
            break
        for p, i in enumerate(programOut):
            if len(nextGlobalPacket) <= p:
                nextGlobalPacket.append(0)
            nextGlobalPacket[p] = nextGlobalPacket[p]^ord(i)
    writ = "".join(map(chr,nextGlobalPacket))
    print("appending to global out", writ)
        
    buffer = []
    enumerateBits(writ,bufferToOut)
    print(buffer)
        
    with open(designatedBuffer, "a", encoding="utf-8") as file:
        file.write(writ)
    print()
    if input("would you like to stop the experiment yes = 'yes'") == "yes":
        break
