import sys
import Layers
import os

myIP = "10.10.10.2"
myMAC = "00:00:00:00:00:02"
directoryLocation = "testNetworkAgent2"

imput = Layers.layer4Reseave(myIP, directoryLocation, True, myMAC)

discoverySent = Layers.longTermLoad(directoryLocation+"/discoverySentFile.txt", "False")

if (os.environ.get("NETWORK_PHASE") == "discovery"
        and discoverySent == "False"
        and os.environ.get("DISCOVERY_AGENT") == "2"):
    Layers.layer4Send(imput[0], "", "10.10.10.6",
                      directoryLocation, myIP, myMAC)
    Layers.longTermSave(directoryLocation+"/discoverySentFile.txt", "True")
else:
    Layers.layer4Send(imput[0], None, None,
                      directoryLocation, myIP, myMAC)