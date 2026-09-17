import sys
import Layers

myIP = "10.10.10.3"
directoryLocation = "testNetworkAgent3"
imput = Layers.layer3Reseave(myIP, directoryLocation, False)
Layers.layer3Send(imput[0]+"| reseaved "+str(imput[3]), None, None, directoryLocation, "10.10.10.3")
