import sys
import Layers

myIP = "10.10.10.2"
routingTable = {"10.10.10.1":[1,"10.10.10.1"], "10.10.10.3":[2,"10.10.10.3"]}
bufferFile = "testNetworkAgent2/AgentSaveData.txt"
imput = Layers.layer3Reseave(myIP, bufferFile, routingTable)
if imput == None:
    sys.exit()
Layers.layer3Send(imput[0], None, None, routingTable)
