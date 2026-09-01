import sys
import Layers

myIP = "10.10.10.3"
routingTable = {"10.10.10.1":[2,"10.10.10.2"], "10.10.10.2":[2,"10.10.10.2"]}
bufferFile = "testNetworkAgent3/AgentSaveData.txt"
imput = Layers.layer3Reseave(myIP, bufferFile, None)
if imput == None:
    sys.exit()
Layers.layer3Send(imput[0]+"| reseaved "+str(imput[2]), None, None, routingTable)
