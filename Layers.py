import sys
#does not work on my computer
#sys.stdin.reconfigure(encoding="latin-1")
#sys.stdout.reconfigure(encoding="latin-1")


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


def layer1Send(flaverText, network, message):
    if message != "":
        message = "".join(prittyHuffmanEncode(message[i:i+254]+(chr(0)*(254-len(message[i:i+254])))) for i in range((len(message)+253)//254))

    print(flaverText + "\n" + str(network) + "\n" + message, end="")


def layer1Reseave():
    imput = sys.stdin.read()

    network = int(imput.split("\n")[0])
    ogmessage = "\n".join(imput.split("\n")[1:])

    message = prittyHuffmanDecode(ogmessage)

    if message == None:
        return [" | detected uncorrectable data "+ogmessage+"|"+str(len(ogmessage)), network, None]

    message = stripNullValues(message)

    return ["", network, message]


def layer2Send(flaverText, network, oldMessage, targetIP):
    message = targetIP + "," + oldMessage

    newMessage = "$s" + message.replace("$", "$$") + "$e"

    layer1Send(flaverText, network, newMessage)


def layer2Reseave(myIP, bufferFile):
    imput = layer1Reseave()

    if imput[2] == None:
        return imput

    # Open the buffer file.
    # "a+" creates the file if it does not already exist.
    with open(bufferFile, "a+", encoding="latin-1") as file:
        file.seek(0)
        imput[2] = imput[2] + file.read()

    if imput[2] and imput[2][-1] == "$":
        with open(bufferFile, "w", encoding="latin-1") as file:
            file.write(imput[2])

        return [
            imput[0] + " | layer 2 is waiting for more input",
            imput[1],
            None
        ]

    message = []

    i = 0
    logging = False

    while i < len(imput[2]):

        if imput[2][i] == "$":

            if i + 1 < len(imput[2]):

                if imput[2][i + 1] == "$":
                    message.append("$")

                elif imput[2][i + 1] == "s":
                    logging = True

                elif imput[2][i + 1] == "e":
                    logging = False

                    with open(bufferFile, "w", encoding="latin-1") as file:
                        file.write(imput[2][i + 2:])

                    break

                i += 1

        elif logging:
            message.append(imput[2][i])

        i += 1

    message = "".join(message)

    if logging:

        imput[0] = imput[0] + " | layer 2 is stashing some input"

        with open(bufferFile, "w", encoding="latin-1") as file:
            file.write(message)

        return [
            imput[0] + " | layer 2 is waiting for more input",
            imput[1],
            None
        ]

    imput[0] = imput[0] + " | layer 2 message = " + message.replace(
        "\n",
        "$n"
    )

    sp = message.split(",")

    if sp[0] == myIP:
        return (
            imput[0] + " | layer 2 reseaved for self",
            imput[1],
            ",".join(sp[1:])
        )

    return [
        imput[0] + " | layer 2 dropped it",
        imput[1],
        None
    ]


def layer3Send(flaverText, oldMessage, targetIP, routingTable):

    if targetIP == None:
        layer1Send(flaverText, 0, "")
        return

    newMessage = targetIP + "," + oldMessage

    layer2Send(
        flaverText,
        routingTable[targetIP][0],
        newMessage,
        routingTable[targetIP][1]
    )


# Returning None means you are sending something
def layer3Reseave(myIP, bufferFile, routingTable):

    # Receive from layer 2
    imput = layer2Reseave(myIP, bufferFile)

    if imput[2] == None:
        return imput

    sp = imput[2].split(",")

    # Message is intended for this agent
    if sp[0] == myIP:
        return (
            imput[0] + " | layer 3 reseaved for self",
            imput[1],
            ",".join(sp[1:])
        )

    # Forward message if this agent is acting as a router
    if (
        routingTable != None
        and imput[1] != routingTable[sp[0]][0]
    ):
        layer3Send(
            imput[0] + " | layer 3 to resending out",
            ",".join(sp[1:]),
            sp[0],
            routingTable
        )

        return None

    # Otherwise drop the message
    return [
        imput[0] + " | layer 3 dropped it",
        imput[1],
        None
    ]
