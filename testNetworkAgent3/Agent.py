import sys
import Layers

myIP = "10.10.10.3"
directoryLocation = "testNetworkAgent3"
imput = Layers.layer4Reseave(myIP, directoryLocation, False)
Layers.layer4Send(imput[0]+"| reseaved "+str(imput[3]), None, None, directoryLocation, "10.10.10.3")
