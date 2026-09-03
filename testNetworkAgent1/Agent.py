import sys
import Layers

myIP = "10.10.10.1"
#routingTable = {"10.10.10.2":[1,"10.10.10.2"], "10.10.10.3":[1,"10.10.10.2"]}
bufferFile = "testNetworkAgent1/AgentSaveData.txt"
routingTable = "testNetworkAgent1/routingTableFile.txt"

Layers.layer3Send("", "test", "10.10.10.3", routingTable, "10.10.10.1")
