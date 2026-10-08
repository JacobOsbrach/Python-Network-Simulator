import sys
import Layers

myIP = "10.10.10.2"
myMAC = "00:00:00:00:00:02"
directoryLocation = "testNetworkAgent2"
imput = Layers.layer4Reseave(myIP, directoryLocation, True, myMAC)
Layers.layer4Send(imput[0], None, None, directoryLocation, myIP, myMAC)
