import sys
import Layers

myIP = "10.10.10.6"
#routingTable = {"10.10.10.1": [4, "10.10.10.4"], "10.10.10.2": [4, "10.10.10.4"], "10.10.10.3": [4, "10.10.10.4"], "10.10.10.4": [4, "10.10.10.4"]}
bufferFile = "testNetworkAgent6/AgentSaveData.txt"
routingTable = "testNetworkAgent3/routingTableFile.txt"
imput = Layers.layer3Reseave(myIP, bufferFile, routingTable, False)
if imput == None:
    sys.exit()
Layers.layer3Send(imput[0], None, None, routingTable, "10.10.10.6")
