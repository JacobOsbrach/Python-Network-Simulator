import sys
from pathlib import Path
import random
import pickle
#does not work on my computer
#sys.stdin.reconfigure(encoding="latin-1")
#sys.stdout.reconfigure(encoding="latin-1")

def setup(myIP, directoryLocation, globs):
    file = Path(directoryLocation + "/AgentSaveDataFile.txt")
    if file.exists():
        with open(directoryLocation + "/AgentSaveDataFile.txt", "rb") as f:
            saves = pickle.load(f)
            for i in saves:
                if i[0] != "_":
                    globs[i] = saves[i]



    return layer4Reseave(myIP, directoryLocation, True)

def tairDown(flaverText, oldMessage, targetIP, directoryLocation, myIP, globs):
    layer4Send(flaverText, oldMessage, targetIP, directoryLocation, myIP)
    saves = {}
    name, value = 0,0    
    for name, value in globs.items():
        try:
            pickle.dumps(value)
            saves[name] = value
        except (TypeError, pickle.PicklingError):
            pass
        
    with open(directoryLocation + "/AgentSaveDataFile.txt", "wb") as f:
        pickle.dump(saves, f)
    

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


buffer = []


def huffmanEncode(data):
    global buffer
    buffer = []

    def bufferToOut(value,location):
        global buffer

        if location == 0:
            buffer.append(0)
            buffer.append(0)
            buffer.append(0)
        elif len(bin(len(buffer))) != len(bin(len(buffer)-1)):
            buffer.append(0)

        loc = len(buffer)
        buffer.append(value)

        if value:
            buffer[0] = buffer[0]^1
            fliploc = 1

            while loc > 0:
                if loc&1:
                    buffer[fliploc] = buffer[fliploc]^1
                    buffer[0] = buffer[0]^1

                loc = loc>>1
                fliploc = fliploc<<1

    enumerateBits(data,bufferToOut)

    return bufferToString(buffer)


fliplocation = 0
badData = 0


def huffmanDecode(imp):
    global buffer
    global fliplocation
    global badData

    if imp == "":
        return ""

    badData = 0
    fliplocation = 0

    def logOnes(value,location):
        global fliplocation
        global badData

        if value:
            fliplocation = fliplocation^location
            badData = 1-badData

    enumerateBits(imp,logOnes)

    if badData == 0 and fliplocation != 0:
        return None

    if badData == 1:
        if fliplocation//8 >= len(imp):
            return None

        imp = imp[:fliplocation//8]+chr(ord(imp[fliplocation//8])^1<<(7-(fliplocation%8)))+imp[fliplocation//8+1:]

    buffer = []

    def bufferToOut(value,location):
        global buffer

        if location > 1 and len(bin(location)) == len(bin(location-1)):
            buffer.append(value)

    enumerateBits(imp,bufferToOut)

    return bufferToString(buffer)


def toManChester(data):
    global buffer

    buffer = [0]*9
    buffer.append(0)
    buffer.append(0)
    buffer.append(0)
    buffer.append(1)
    buffer.append(1)
    buffer.append(1)

    def bufferToOut(value,location):
        global buffer

        if value:
            buffer.append(1)
            buffer.append(1)
            buffer.append(1)
            buffer.append(0)
            buffer.append(0)
            buffer.append(0)
        else:
            buffer.append(0)
            buffer.append(0)
            buffer.append(0)
            buffer.append(1)
            buffer.append(1)
            buffer.append(1)

    enumerateBits(data,bufferToOut)

    for i in range(9):
        buffer.append(0)

    return bufferToString(buffer)


def fromManChester(data):
    global buffer
    buffer = []

    if data == "":
        return ""

    def bufferToOut(value,location):
        global buffer

        if value:
            buffer.append(1)
        else:
            buffer.append(0)

    enumerateBits(data,bufferToOut)

    if len(buffer) == 0:
        return ""

    smoothed = []

    for i in range(len(buffer)):
        start = max(0, i - 1)
        end = min(len(buffer), i + 2)

        window = buffer[start:end]

        if sum(window) >= len(window) / 2:
            smoothed.append(1)
        else:
            smoothed.append(0)

    buffer = smoothed

    last = buffer[0]
    length = 1
    onepip = []

    for i in buffer[1:]:
        if i != last:
            amount = round(length / 3)

            if amount < 1:
                amount = 1

            for _ in range(amount):
                onepip.append(last)

            last = i
            length = 1
        else:
            length += 1

    amount = round(length / 3)

    if amount < 1:
        amount = 1

    for _ in range(amount):
        onepip.append(last)

    i = 0

    while i < len(onepip):
        if onepip[i] == 0:
            i += 1
        else:
            i += 1
            break

    ans = []

    while i + 1 < len(onepip):
        first = onepip[i]
        second = onepip[i + 1]

        if first == 1 and second == 0:
            ans.append(1)
        elif first == 0 and second == 1:
            ans.append(0)

        i += 2

    return bufferToString(ans)


def stripNullValues(data):
    ans = []
    off = True

    for i in data[::-1]:
        if ord(i) == 0 and off:
            continue

        off = False
        ans.append(i)

    return "".join(ans[::-1])
buffer2 = []
def prittyHuffmanEncode(data):
    global buffer
    global buffer2
    norm = huffmanEncode(data)
    buffer = []
    buffer2 = []

    def bufferToOut(value,location):
        global buffer
        global buffer2

        if location == 0 or location == 1 or len(bin(location)) != len(bin(location-1)):
            buffer2.append(value)
        else:
            buffer.append(value)

    enumerateBits(norm,bufferToOut)
    zeroPad = (0 if len(bin(len(buffer)+len(buffer2))) != len(bin(len(buffer)+len(buffer2)-1)) else 2**(len(bin(len(buffer)+len(buffer2)))-2)-(len(buffer)+len(buffer2)))
    return bufferToString(buffer+[0]*zeroPad+buffer2)
def prittyHuffmanDecode(data):
    global buffer
    global buffer2
    buffer = []

    def bufferToOut(value,location):
        global buffer
        buffer.append(value)

    enumerateBits(data,bufferToOut)
    buffer2 = buffer[-(len(bin(len(buffer)))-2):]
    buffer = buffer[:-len(buffer2)]
    p = 0
    for i in buffer2:
        buffer.insert(p,i)
        p = p<<1 if p != 0 else 1
    norm = huffmanDecode(bufferToString(buffer))
    return norm

def longTermSave(fileName, save):
    file = Path(fileName)
    if not file.exists():
        file.touch()
    with open(fileName, "w") as file:
        file.write(save)

def longTermLoad(fileName, default):
    file = Path(fileName)
    if not file.exists():
        longTermSave(fileName, default)
    with open(fileName, "r") as file:
        return file.read()
    

def layer1Send(flaverText, network, message):
    mes = message+(chr(0)*(254-len(message)))
    sys.stdout.buffer.write((flaverText + "\n" + " ".join(map(str,network)) + "\n" + prittyHuffmanEncode(mes)).encode("latin-1"))
    sys.stdout.buffer.flush()
def layer1Reseave(directoryLocation):
    flavorText = ""
    longTermSave(directoryLocation+"/clockFile.txt", str(int(longTermLoad(directoryLocation+"/clockFile.txt", "0"))+1))
    imput = sys.stdin.read()
    #flavorText = flavorText + " | layer 1 input message = " + imput.replace("\n", "$n")
    network = int(imput.split("\n")[0])
    seanPorts = eval(longTermLoad(directoryLocation+"/seanPortsFile.txt", "[]"))
    if network not in seanPorts:
        seanPorts.append(network)
    if network == seanPorts[0]:
        longTermSave(directoryLocation+"/sentPortsFile.txt", "[]")
    longTermSave(directoryLocation+"/seanPortsFile.txt", str(seanPorts))
    ogmessage = "\n".join(imput.split("\n")[1:])
    ogmessage = ogmessage[:256]
    #flavorText = flavorText + " | layer 1 ogmessage = " + ogmessage.replace("\n", "$n")

    message = prittyHuffmanDecode(ogmessage)
    #flavorText = flavorText + " | layer 1 message = " + message.replace("\n", "$n")

    if message == None:
        return [" | detected uncorrectable data "+ogmessage+"|"+str(len(ogmessage)), network, False, None, None]
    message = stripNullValues(message)
    #flavorText = flavorText + " | layer 1 message no nulls = " + message.replace("\n", "$n")
    return [flavorText, network, True, message, None]

def layer1_5Send(flaverText, network, message, directoryLocation):
    newmessage = ""
    packetQFile = directoryLocation+"/packetQFile.txt"
    paskets = eval(longTermLoad(packetQFile, "[]"))
    if message != "":
        newPackets = [[network, message[i:i+254]] for i in range((len(message)+253)//254)]
        #flaverText = flaverText+" | layer 1_5 adding "+str(newPackets)
        paskets = paskets+newPackets
        longTermSave(packetQFile, str(paskets))
    if len(paskets) > 0 and random.random() < 0.5:
        usedPorts = eval(longTermLoad(directoryLocation+"/sentPortsFile.txt", "[]"))
        for c,p in enumerate(paskets):
            for j in p[0]:
                if j in usedPorts:
                    break
            else:
                layer1Send(flaverText, p[0], p[1])
                usedPorts = usedPorts+p[0]
                longTermSave(directoryLocation+"/sentPortsFile.txt", str(usedPorts))
                break
    else:
        network = [0]
        newmessage = ""
        layer1Send(flaverText + f"| not sending but len(paskets) = {len(paskets)}", network, newmessage)
def layer1_5Reseave(directoryLocation):
    imp = layer1Reseave(directoryLocation)
    #imp[0] = imp[0]+" | layer 1_5 input message = " + imp[3].replace("\n", "$n")

    packetQFile = directoryLocation+"/packetQFile.txt"
    paskets = eval(longTermLoad(packetQFile, "[]"))
    if len(paskets) > 0 and imp[2] and imp[3] == paskets[0][1] and imp[1] in paskets[0][0]:
        imp[0] = imp[0]+" | layer 1_5 acknolege sean"
        paskets[0][0].remove(imp[1])
    while len(paskets) > 0 and (len(paskets[0][0]) == 0 or 0 in paskets[0][0]):
        imp[0] = imp[0]+" | layer 1_5 acknolege done"
        paskets = paskets[1:]
    longTermSave(packetQFile, str(paskets))
    return imp

macTable = { # needs to follow ARP next
    "10.10.10.1": "00:00:00:00:00:01",
    "10.10.10.2": "00:00:00:00:00:02",
    "10.10.10.3": "00:00:00:00:00:03",
    "10.10.10.4": "00:00:00:00:00:04",
    "10.10.10.6": "00:00:00:00:00:06"
}

ipTable = {mac: ip for ip, mac in macTable.items()}

def layer2Send(flaverText, network, oldMessage, targetIP, myIP, directoryLocation):
    if targetIP == "0.0.0.0":
        layer3TargetIP = oldMessage.split(",")[0]
        targetMAC = macTable.get(layer3TargetIP, "FF:FF:FF:FF:FF:FF")
    else:
        targetMAC = macTable.get(targetIP, "FF:FF:FF:FF:FF:FF")

    myMAC = macTable.get(myIP, "FF:FF:FF:FF:FF:FF")
    message = targetMAC + "," + myMAC + "," + oldMessage # adds layer 2 frame
    newMessage = "$s" + message.replace("$", "$$") + "$e"
    layer1_5Send(flaverText, network, newMessage, directoryLocation)

def layer2Reseave(myIP, directoryLocation):
    bufferFile = directoryLocation + "/bufferFile.txt"
    file = Path(bufferFile)
    if not file.exists():
        file.touch()
    imput = layer1_5Reseave(directoryLocation)
    if not(imput[2]):
        return imput
    # Open the buffer file.
    # "a+" creates the file if it does not already exist.
    with open(bufferFile, "r") as file:
        file.seek(0)
        #imput[3] = file.read()+imput[3]
    if imput[3] and imput[3][-1] == "$":
        with open(bufferFile, "w", encoding="latin-1") as file:
            file.write(imput[3])
        return [
            imput[0] + " | layer 2 is waiting for more input",
            imput[1],
            False,
            None,
            None
        ]
    message = []
    i = 0
    imput[0] = imput[0] + " | layer 2 input message = " + imput[3].replace("\n", "$n")

    logging = False
    while i < len(imput[3]):
        if imput[3][i] == "$":
            if i + 1 < len(imput[3]):
                if imput[3][i + 1] == "$":
                    message.append("$")
                elif imput[3][i + 1] == "s":
                    logging = True
                elif imput[3][i + 1] == "e":
                    logging = False
                    with open(bufferFile, "w") as file:
                        file.write(imput[3][i + 2:])
                    break
                i += 1
        elif logging:
            message.append(imput[3][i])
        i += 1
    message = "".join(message)
    if logging or len(message) == 0:
        imput[0] = imput[0] + f" | layer 2 is stashing {logging} input"
        with open(bufferFile, "w", encoding="latin-1") as file:
            file.write(message)
        return [
            imput[0] + (" | layer 2 is waiting for more input" if len(message) == 0 else ""),
            imput[1],
            False,
            None,
            None
        ]
    imput[0] = imput[0] + " | layer 2 message = " + message.replace("\n", "$n")

    sp = message.split(",")

    myMAC = macTable.get(myIP, "FF:FF:FF:FF:FF:FF")
    sourceIP = ipTable.get(sp[1], "0.0.0.0")

    if (sp[0] == myMAC or sp[0] == "FF:FF:FF:FF:FF:FF") and sp[1] != myMAC:
        return [
            imput[0] + " | layer 2 reseaved for self",
            imput[1],
            True,
            ",".join(sp[2:]),
            sourceIP
        ]

    return [
        imput[0] + " | layer 2 dropped it",
        imput[1],
        False,
        ",".join(sp[2:]),
        sourceIP
    ]


def layer3Send(flaverText, oldMessage, targetIP, directoryLocation, myIP, timeToLive, skipLine = -1, overRideSender = None):
    routingTableFileName = directoryLocation+"/routingTableFile.txt"
    file = Path(routingTableFileName)
    if not file.exists():
        file.touch()
        
    if overRideSender == None:
        overRideSender = myIP
    with open(routingTableFileName, "r") as file:
        contenc = file.read()
        if len(contenc) and contenc[0] == "{":
            routingTable = eval(contenc)
    if len(contenc) == 0 or contenc[0] != "{":
        routingTable = {}
        with open(routingTableFileName, "w") as file:
            file.write(str(routingTable))
            
    if targetIP == None:
        layer1_5Send(flaverText, [0], "", directoryLocation)
        return

    newMessage = targetIP + "," + overRideSender + "," + str(timeToLive) + "," + oldMessage
    seanPorts = eval(longTermLoad(directoryLocation+"/seanPortsFile.txt", "[]"))
    layer2Send(
        flaverText,
        [routingTable[targetIP][0]] if targetIP in routingTable else [i for i in seanPorts if i != skipLine],
        newMessage,
        routingTable[targetIP][1] if targetIP in routingTable else "0.0.0.0",
        myIP, directoryLocation
    )


# Returning None means you are sending something
def layer3Reseave(myIP, directoryLocation, beARouter):
    routingTableFileName = directoryLocation+"/routingTableFile.txt"
    
    file = Path(routingTableFileName)
    if not file.exists():
        file.touch()
        
    with open(routingTableFileName, "r") as file:
        contenc = file.read()
        if len(contenc) and contenc[0] == "{":
            routingTable = eval(contenc)
    if len(contenc) == 0 or contenc[0] != "{":
        routingTable = {}
        with open(routingTableFileName, "w") as file:
            file.write(str(routingTable))
    # Receive from layer 2
    imput = layer2Reseave(myIP, directoryLocation)

    if imput[3] == None:
        return imput
    sp = imput[3].split(",")
    if imput[4]:
        routingTable[imput[4]] = [imput[1],imput[4]]
        routingTable[sp[1]] = [imput[1],imput[4]]
        with open(routingTableFileName, "w") as file:
            file.write(str(routingTable))
    
    if not(imput[2]):
        return imput

    # Message is intended for this agent
    if sp[0] == myIP:
        return [
            imput[0] + " | layer 3 reseaved for self",
            imput[1],
            True,
            ",".join(sp[3:]),
            sp[1]
        ]

    # Forward message if this agent is acting as a router
    if (beARouter and (sp[0] not in routingTable or imput[1] != routingTable[sp[0]][0])) and int(sp[2])-1 > 0:
        layer3Send(
            imput[0] + " | layer 3 to resending out",
            ",".join(sp[3:]),
            sp[0],
            directoryLocation,
            myIP,
            int(sp[2])-1,
            imput[1],
            sp[1]
        )

        sys.exit()

    # Otherwise drop the message
    return [
        imput[0] + " | layer 3 dropped it",
        imput[1],
        False,
        None,
        None
    ]



def layer4Send(flaverText, oldMessage, targetIP, directoryLocation, myIP):
    layer4SetionList = eval(longTermLoad(directoryLocation+"/layer4SetionSenderListFile.txt", "{}"))
    layer4SendQ = eval(longTermLoad(directoryLocation+"/layer4SendQFile.txt", "[]"))
    time = int(longTermLoad(directoryLocation+"/clockFile.txt", "0"))
    if oldMessage != None:
        if targetIP not in layer4SetionList:
            setionID = str(random.random())
            layer4SetionList[targetIP] = {setionID:[5, []]}#{ip:{setionID:[expectedTimeOfFlight, [packet list]]}}
            #layer4SendQ.append([time,targetIP,setionID,"SYN"+","+setionID + "," + str(time)])
        else:
            setionID = [i for i in layer4SetionList[targetIP]][0]
        layer4SendQ.append([-1,targetIP,setionID,"SEND"+","+setionID + "," + str(time) + "," + str(len(layer4SetionList[targetIP][setionID][1])) + "," + oldMessage])
        layer4SetionList[targetIP][setionID][1].append(oldMessage)
    
    message = None
    if len(layer4SendQ) > 0:
        message = layer4SendQ[0]
        layer4SendQ = layer4SendQ[1:]
    """
    newSendQ = []
    for i in layer4SendQ:
        if message == None:
            if i[0] <= time:
                message = i
                if i[0] > 0:
                    layer4SetionList[i[1]][i[2]][0] += 5
                    i[0] = time+layer4SetionList[targetIP][setionID][0]
                    newSendQ.append(i)
        else:
            newSendQ.append(i)
    layer4SendQ = newSendQ
    """
    
    longTermSave(directoryLocation+"/layer4SetionSenderListFile.txt", str(layer4SetionList))
    longTermSave(directoryLocation+"/layer4SendQFile.txt", str(layer4SendQ))
    if message == None:
        layer3Send(flaverText, None, None, directoryLocation, myIP, 0)
    else:
        layer3Send(flaverText, message[3], message[1], directoryLocation, myIP, 5)
def layer4Reseave(myIP, directoryLocation, beARouter):
    imput = layer3Reseave(myIP, directoryLocation, beARouter)
    layer4SetionSendList = eval(longTermLoad(directoryLocation+"/layer4SetionSenderListFile.txt", "{}"))
    layer4SetionList = eval(longTermLoad(directoryLocation+"/layer4SetionReseaverListFile.txt", "{}"))
    layer4ReseaveQ = eval(longTermLoad(directoryLocation+"/layer4ReseaveQFile.txt", "[]"))
    layer4SendQ = eval(longTermLoad(directoryLocation+"/layer4SendQFile.txt", "[]"))
    time = int(longTermLoad(directoryLocation+"/clockFile.txt", "0"))
    if imput[2]:
        
        sp = imput[3].split(",")
        imput[0] += " | layer 4 reseaved " + str(sp)
        if imput[4] not in layer4SetionList:
            layer4SetionList[imput[4]] = {}
        if sp[1] not in layer4SetionList[imput[4]]:
            layer4SetionList[imput[4]][sp[1]] = [0,0,{}]
        imput[0] += " | layer 4 layer4SetionList of packet = " + str(layer4SetionList[imput[4]][sp[1]])
        #if sp[0] == "SYN":
        if sp[0] == "SEND":
            pasketNumber = int(sp[3])
            message = ",".join(sp[4:])
            layer4SetionList[imput[4]][sp[1]][1] = max(layer4SetionList[imput[4]][sp[1]][1],pasketNumber)
            if pasketNumber == layer4SetionList[imput[4]][sp[1]][0]:
                layer4SetionList[imput[4]][sp[1]][0] += 1
                imput[0] += " | layer 4 correct packer"

                layer4ReseaveQ.append([imput[0], imput[1], True, message, imput[4]])
                while layer4SetionList[imput[4]][sp[1]][0] in layer4SetionList[imput[4]][sp[1]][2]:
                    layer4ReseaveQ.append(layer4SetionList[imput[4]][sp[1]][2][layer4SetionList[imput[4]][sp[1]][0]])
                    del layer4SetionList[imput[4]][sp[1]][2][layer4SetionList[imput[4]][sp[1]][0]]
                    layer4SetionList[imput[4]][sp[1]][0] += 1
            elif pasketNumber > layer4SetionList[imput[4]][sp[1]][0]:
                layer4SetionList[imput[4]][sp[1]][2][pasketNumber] = [imput[0], imput[1], True, message, imput[4]]
                requestNumbers = []
                for i in range(layer4SetionList[imput[4]][sp[1]][0], layer4SetionList[imput[4]][sp[1]][1]):
                    if i not in layer4SetionList[imput[4]][sp[1]][2]:
                        requestNumbers.append(i)
                layer4SendQ.append([-1,imput[4],sp[1],"REQ" + "," + sp[1] + "," + str(time) + "," + " ".join(map(str,requestNumbers))])
            if pasketNumber%10 == 0:
                layer4SendQ.append([-1,imput[4],sp[1],"ACK" + "," + sp[1] + "," + str(time) + "," + " "])
        if sp[0] == "REQ":
            for i in sp[3].split(" "):
                layer4SendQ.append([-1,imput[4],sp[1],"SEND"+","+sp[1] + "," + str(time) + "," + i + "," + layer4SetionSendList[imput[4]][sp[1]][1][int(i)]])
        
    message = [None, None, False, None, None]
    if len(layer4ReseaveQ) > 0:
        message = layer4ReseaveQ[0]
        layer4ReseaveQ = layer4ReseaveQ[1:]
    message[0] = imput[0]
    longTermSave(directoryLocation+"/layer4SetionReseaverListFile.txt", str(layer4SetionList))
    longTermSave(directoryLocation+"/layer4ReseaveQFile.txt", str(layer4ReseaveQ))
    longTermSave(directoryLocation+"/layer4SendQFile.txt", str(layer4SendQ))
    longTermSave(directoryLocation+"/layer4SetionSenderListFile.txt", str(layer4SetionSendList))
    return message



