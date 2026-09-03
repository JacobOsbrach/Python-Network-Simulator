import sys
import Layers

myIP = "10.10.10.2"
#routingTable = {"10.10.10.1":[1,"10.10.10.1"], "10.10.10.3":[2,"10.10.10.3"]}
bufferFile = "testNetworkAgent2/AgentSaveData.txt"
routingTable = "testNetworkAgent2/routingTableFile.txt"
imput = Layers.layer3Reseave(myIP, bufferFile, routingTable, True)
if not(imput):
    sys.exit()
Layers.layer3Send(imput[0], None, None, routingTable, "10.10.10.2")
