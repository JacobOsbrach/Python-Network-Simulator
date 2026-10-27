from pathlib import Path
from tkinter import messagebox
import Layers
import os


computerSpecificStuffFile = "computerSpecific.txt"
defaultComputerSpecificStuff = """useGUI = False
silenced = False
quickSkip = False"""
useGUI = False
silenced = False
quickSkip = False
file = Path(computerSpecificStuffFile)

if not file.exists():
    file.touch()
    with open(computerSpecificStuffFile, "w") as f:
        f.write(defaultComputerSpecificStuff)
with open(computerSpecificStuffFile, "r") as f:
    exec(f.read())
    
if useGUI:
    from NetworkGUI import NetworkGUI

listeners = [
    [],
    ["testNetworkAgent1", "testNetworkAgent2"],
    ["testNetworkAgent2", "testNetworkAgent3", "testNetworkAgent4"],
    ["testNetworkAgent2", "testNetworkAgent5"],
    ["testNetworkAgent4", "testNetworkAgent5", "testNetworkAgent6"]
]
leagleTalkingPorts = {
    "testNetworkAgent1":{1},
    "testNetworkAgent2":{1,2,3},
    "testNetworkAgent3":{2},
    "testNetworkAgent4": {2,4},
    "testNetworkAgent5": {3,4},
    "testNetworkAgent6": {4}
}

for i in leagleTalkingPorts:
    for filename in os.listdir(i):
        if filename.endswith("File.txt"):
            os.remove(os.path.join(i, filename))
        

if False:
    globalBitFlipPropabuility = 0
    localBitFlipPropabuility = 0
    globalBitRepeatPropabuility = 0
    localBitRepeatPropabuility = 0
    globalBitDropPropabuility = 0
    localBitDropPropabuility = 0
else:
    globalBitFlipPropabuility = 1/(256*8*4)
    localBitFlipPropabuility = 1/(256*8*4)
    globalBitRepeatPropabuility = 0
    localBitRepeatPropabuility = 0
    globalBitDropPropabuility = 0
    localBitDropPropabuility = 0

import subprocess
import sys
import random
import os

r = lambda x: int(random.random() * x)


def gbap(imp, locInImp):
    return (
        (ord(imp[locInImp // 8]) >> (7 - (locInImp % 8))) & 1
        if locInImp // 8 < len(imp)
        else 0
    )


def enumerateBits(imp, function):
    locInImp = 0

    while locInImp // 8 < len(imp):
        nextbyte = 0

        for i in range(7, -1, -1):
            nextbit = (
                gbap(imp, locInImp)
                if locInImp // 8 < len(imp)
                else 0 / 0
            )

            function(nextbit, locInImp)
            locInImp += 1


def bufferToString(buf):
    ans = []

    for p, v in enumerate(buf):
        if p % 8 == 0:
            ans.append(0)

        ans[-1] = ans[-1] | (v << (7 - (p % 8)))

    return "".join(map(chr, ans))


def bufferToOut(value, location):
    global buffer

    if location > 1 and len(bin(location)) == len(bin(location - 1)):
        buffer.append(value)


buffer = []

designatedBuffer = "messageBuffer.txt"

networkLines = [""] * len(listeners)

packetSize = 256

# Start GUI
if useGUI:
    gui = NetworkGUI(len(networkLines))


def noise(
    imp,
    bitFlipPropabuility,
    bitRepeatPropabuility,
    bitDropPropabuility
):
    ans = []
    locInImp = 0

    while locInImp // 8 < len(imp):
        nextbyte = 0

        for i in range(7, -1, -1):
            nextbit = gbap(imp, locInImp)
            locInImp += 1

            if random.random() < bitFlipPropabuility:
                nextbit = 1 - nextbit

            if random.random() < bitRepeatPropabuility:
                locInImp -= 1

            if random.random() < bitDropPropabuility:
                locInImp += 1

            nextbyte = (nextbyte << 1) | nextbit

        ans.append(chr(nextbyte))

    return "".join(ans)


def getNextGobalPacket(networkNumber):
    imp = networkLines[networkNumber]

    if len(imp) < packetSize:
        imp = imp + noise(
            chr(0) * (packetSize - len(imp)),
            globalBitFlipPropabuility,
            globalBitRepeatPropabuility,
            globalBitDropPropabuility
        )

    packet = imp[:packetSize]
    remainder = imp[packetSize:]

    networkLines[networkNumber] = remainder

    return packet

discoveryCycles = discoveryCycles = 6
cycleCount = 0

while True:

    if cycleCount < discoveryCycles:
        os.environ["NETWORK_PHASE"] = "discovery"
        os.environ["DISCOVERY_AGENT"] = str(cycleCount + 1) if cycleCount < 6 else "0"
    else:
        os.environ["NETWORK_PHASE"] = "normal"
        os.environ["DISCOVERY_AGENT"] = "0"

    lineWrights = [[] for _ in range(len(networkLines))]

    for j in range(len(networkLines)):
        inp = getNextGobalPacket(j)
        if not(silenced):
            print(f"line {j} packet =", inp)
        if useGUI:
            if False:
                gui.update_line(j, "Packet received")
        for i in listeners[j]:
            if useGUI:
                if False:
                    if i == "testNetworkAgent1":
                        gui.update_agent(1, f"Sending to {i}")
                    elif i == "testNetworkAgent2":
                        gui.update_agent(2, f"Sending to {i}")
                    elif i == "testNetworkAgent3":
                        gui.update_agent(3, f"Sending to {i}")
                    elif i == "testNetworkAgent4":
                        gui.update_agent(4, f"Sending to {i}")
                    elif i == "testNetworkAgent5":
                        gui.update_agent(5, f"Sending to {i}") # new agent for loop
                    elif i == "testNetworkAgent6":
                        gui.update_agent(6, f"Sending to {i}")
            tosend = noise(
                inp,
                localBitFlipPropabuility,
                localBitRepeatPropabuility,
                localBitDropPropabuility
            )
            tosend = str(j) + "\n" + tosend
            if not(silenced):
                print(f"sending agent {i}\n{tosend}")
            result = subprocess.run(
                [sys.executable, "-m", i+".Agent"],
                input=tosend.encode("latin-1"),
                capture_output=True#,
                #text=True,
                #encoding="latin-1"
            )
            rawOut = result.stdout.decode("latin-1")
            if not(silenced):
                print(f"agent {i} said\n{rawOut}")#\n{[rawOut]}")
            if result.stderr:
                if not(silenced):
                    print(f"agent {i} error:",result.stderr)
            if not rawOut.strip():
                if not(silenced):
                    print(f"Agent {i} did not return any output.")
                if useGUI:
                    gui.update_line(j, "Agent returned no output")
                continue
            agentMessage = rawOut.split("\n")[0]
            if useGUI:
                if i == "testNetworkAgent1":
                    gui.update_agent(1, agentMessage)
                elif i == "testNetworkAgent2":
                    gui.update_agent(2, agentMessage)
                elif i == "testNetworkAgent3":
                    gui.update_agent(3, agentMessage)
                elif i == "testNetworkAgent4":
                    gui.update_agent(4, agentMessage)
                elif i == "testNetworkAgent5":
                    gui.update_agent(5, agentMessage)
                elif i == "testNetworkAgent6":
                    gui.update_agent(6, agentMessage)
            try:
                splt = rawOut.split("\n")
                if len(splt) < 3:
                    if not(silenced):
                        print(f"Agent {i} returned an unexpected format.")
                        print("Expected: debug line, network line number, data")
                    if useGUI:
                        gui.update_line(j,"Invalid Agent response")
                    continue
                lines = list(map(int,splt[1].split(" ")))
                rawOut = "\n".join(splt[2:])
                programOut = noise(
                    rawOut,
                    globalBitFlipPropabuility,
                    globalBitRepeatPropabuility,
                    globalBitDropPropabuility
                )

                if useGUI:
                    displayProgramOut = programOut.replace(chr(0), "")
                    gui.log_message(
                        f"Program output from {i}: {repr(displayProgramOut)}"
                    )

                #print(f"programOut =\n{programOut}\n{[programOut]}")
            except Exception as e:
                
                if not(silenced):
                    print("Error processing Agent output:")
                    print(e)
                if useGUI:
                    gui.update_line(j, "Error processing Agent")
                continue
            for line in lines:
                if line not in leagleTalkingPorts[i]:
                    continue
                for p, k in enumerate(programOut):
                    if len(lineWrights[line]) <= p:
                        lineWrights[line].append(0)
                    lineWrights[line][p] = (lineWrights[line][p] ^ ord(k))
                if useGUI:
                    currentLine = "".join(map(chr, lineWrights[line]))
                    currentLine = currentLine.replace(chr(0), "")
                    gui.log_message(
                        f"Line {line} data: {repr(currentLine)}"
                    )
                    gui.show_line_data(line, currentLine)
        
        if not(silenced):
            print()
    for j in range(len(networkLines)):
        networkLines[j] = "".join(map(chr, lineWrights[j]))
        if useGUI:
            if False:
                gui.update_line(j,"Waiting for next packet")
            else:
                gui.update_line(j,networkLines[j])
    
    print("networkLines =",networkLines)
    if useGUI:
        gui.log_message(
            f"networkLines = {networkLines}"
        )
    if not (silenced):
        print("-" * 30)

    cycleCount += 1

    if useGUI:
        if not(quickSkip) and messagebox.askyesno(
                "Network Simulation",
                "Would you like to stop the experiment?"
        ):
            break
    else:
        
        if not(quickSkip) and input("Would you like to stop the experiment? (yes='yes')") == "yes":
            break
if useGUI:
    if False:
        gui.update_agent(1, "Idle")
        gui.update_agent(2, "Idle")
        gui.update_agent(3, "Idle")

        gui.update_line(1, "Idle")
        gui.update_line(2, "Idle")

    gui.keep_alive()
