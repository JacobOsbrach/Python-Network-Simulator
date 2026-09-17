import sys
import Layers

myIP = "10.10.10.4"
directoryLocation = "testNetworkAgent4"
imput = Layers.layer4Reseave(myIP, directoryLocation, True)
Layers.layer4Send(imput[0], None, None, directoryLocation, "10.10.10.4")
