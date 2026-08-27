import sys
import Layers

myIP = "10.10.10.1"
routingTable = {"10.10.10.2":[1,"10.10.10.2"], "10.10.10.3":[1,"10.10.10.2"]}
bufferFile = "testNetworkAgent1/AgentSaveData.txt"
imput = Layers.layer3Reseave(myIP, bufferFile, None)
if imput == None:
    sys.exit()
Layers.layer3Send(imput[0], "test", "10.10.10.3", routingTable)
