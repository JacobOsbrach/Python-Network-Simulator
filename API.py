from NetworkGUI import NetworkGUI
import Layers

listeners = [
    [],
    ["testNetworkAgent1.Agent", "testNetworkAgent2.Agent"],
    ["testNetworkAgent2.Agent", "testNetworkAgent3.Agent"],
    [],
    []
]

if True:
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


while True:

    lineWrights = [
        []
        for _ in range(len(networkLines))
    ]

    for j in range(len(networkLines)):

        inp = getNextGobalPacket(j)

        print(f"line {j} packet =", inp)

        gui.update_line(
            j,
            "Packet received"
        )

        for i in listeners[j]:

            gui.update_line(
                j,
                f"Sending to {i}"
            )

            tosend = noise(
                inp,
                localBitFlipPropabuility,
                localBitRepeatPropabuility,
                localBitDropPropabuility
            )

            tosend = str(j) + "\n" + tosend

            print(
                f"sending agent {i}",
                tosend
            )

            result = subprocess.run(
                [sys.executable, "-m", i],
                input=tosend,
                capture_output=True,
                text=True,
                encoding="latin-1"
            )

            rawOut = result.stdout

            print(
                f"agent {i} said",
                rawOut
            )

            if result.stderr:
                print(
                    f"agent {i} error:",
                    result.stderr
                )

            if not rawOut.strip():
                print(
                    f"Agent {i} did not return any output."
                )


                gui.update_line(
                    j,
                    "Agent returned no output"
                )

                continue

            agentMessage = rawOut.split("\n")[0]

            gui.update_line(
                j,
                agentMessage
            )

            try:
                splt = rawOut.split("\n")

                if len(splt) < 3:

                    print(
                        f"Agent {i} returned an unexpected format."
                    )

                    print(
                        "Expected: debug line, network line number, data"
                    )
                    gui.update_line(
                        j,
                        "Invalid Agent response"
                    )

                    continue

                line = int(splt[1])

                rawOut = "\n".join(splt[2:])

                programOut = noise(
                    rawOut,
                    globalBitFlipPropabuility,
                    globalBitRepeatPropabuility,
                    globalBitDropPropabuility
                )

            except Exception as e:
                print(
                    "Error processing Agent output:"
                )

                print(e)

                gui.update_line(
                    j,
                    "Error processing Agent"
                )

                continue

            for p, i in enumerate(programOut):

                if len(lineWrights[line]) <= p:
                    lineWrights[line].append(0)

                lineWrights[line][p] = (
                    lineWrights[line][p] ^ ord(i)
                )

        print()

    for j in range(len(networkLines)):

        networkLines[j] = "".join(
            map(chr, lineWrights[j])
        )

        gui.update_line(
            j,
            "Waiting for next packet"
        )

    print(
        "networkLines =",
        networkLines
    )

    print("-" * 30)

    if input(
        "would you like to stop the experiment yes = 'yes'"
    ) == "yes":
        break