import sys
import Layers

myIP = "10.10.10.4"
#routingTable = {"10.10.10.1": [2, "10.10.10.2"], "10.10.10.2": [2, "10.10.10.2"], "10.10.10.3": [2,"10.10.10.3"], "10.10.10.6": [4, "10.10.10.6"]}
bufferFile = "testNetworkAgent4/AgentSaveData.txt"
routingTable = "testNetworkAgent3/routingTableFile.txt"
imput = Layers.layer3Reseave(myIP, bufferFile, routingTable, True)
if imput == None:
    sys.exit()
Layers.layer3Send(imput[0], None, None, routingTable, "10.10.10.4")
