import sys
import Layers

myIP = "10.10.10.3"
#routingTable = {"10.10.10.1":[2,"10.10.10.2"], "10.10.10.2":[2,"10.10.10.2"]}
bufferFile = "testNetworkAgent3/AgentSaveData.txt"
routingTable = "testNetworkAgent3/routingTableFile.txt"
imput = Layers.layer3Reseave(myIP, bufferFile, routingTable, False)
if not(imput):
    sys.exit()
Layers.layer3Send(imput[0]+"| reseaved "+str(imput[3]), None, None, routingTable, "10.10.10.3")
