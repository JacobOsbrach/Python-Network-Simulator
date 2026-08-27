import sys
def layer1Send(flaverText, network, message):
    print(flaverText+"\n"+str(network)+"\n"+message,end="")
def layer1Reseave():
    imput = sys.stdin.read()
    network = int(imput.split("\n")[0])
    message = "\n".join(imput.split("\n")[1:])
    return ["", network, message]

def layer2Send(flaverText, network, oldMessage, targetIP):
    message = targetIP+","+oldMessage
    newMessage = "$s" + message.replace("$","$$") + "$e"
    layer1Send(flaverText, network, newMessage)
    
def layer2Reseave(myIP, bufferFile):
    imput = layer1Reseave()
    with open(bufferFile, "r") as file:
        imput[2] = imput[2]+file.read()
    if imput[2][-1] == "$":
        with open(bufferFile, "w") as file:
            file.write(imput[2])
        return [imput[0]+" | layer 2 is waiting for more input",imput[1],None]
    message = []
    i = 0
    logging = False
    while i < len(imput[2]):
        if imput[2][i] == "$":
            if imput[2][i+1] == "$":
                message.append("$")
            elif imput[2][i+1] == "s":
                logging = True
            elif imput[2][i+1] == "e":
                logging = False
                with open(bufferFile, "w") as file:
                    file.write(imput[2][i+2:])
                break
            i += 1
        elif logging:
            message.append(imput[2][i])
        i += 1
    message = "".join(message)
    if logging:
        imput[0] = imput[0]+" | layer 2 is stashing some input"
        with open(bufferFile, "w") as file:
            file.write(message)
        return [imput[0]+" | layer 2 is waiting for more input",imput[1],None]
    imput[0] = imput[0]+" | layer 2 message = " + message.replace("\n","$n")
    sp = message.split(",")
    if sp[0] == myIP:
        return (imput[0]+ " | layer 2 reseaved for self", imput[1], ",".join(sp[1:]))
    return [imput[0]+ " | layer 2 dropped it", imput[1], None]

def layer3Send(flaverText, oldMessage, targetIP, routingTable):
    if targetIP == None:
        layer1Send(flaverText, 0, "")
        return
    newMessage = targetIP+","+oldMessage
    layer2Send(flaverText, routingTable[targetIP][0], newMessage, routingTable[targetIP][1])

#returning None means you are sending something
def layer3Reseave(myIP, bufferFile, routingTable):#setRouting table to None to not act as router
    imput = layer2Reseave(myIP, bufferFile)
    if imput[2] == None:
        return imput
    sp = imput[2].split(",")
    if sp[0] == myIP:
        return (imput[0]+ " | layer 3 reseaved for self", imput[1], ",".join(sp[1:]))
    if routingTable != None and imput[1] != routingTable[sp[0]][0]:
        layer3Send(imput[0]+ " | layer 3 to resending out", ",".join(sp[1:]), sp[0], routingTable)
        return None
    return [imput[0]+ " | layer 3 dropped it", imput[1], None]

    
