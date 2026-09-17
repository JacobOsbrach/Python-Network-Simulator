import sys
import Layers

myIP = "10.10.10.6"
directoryLocation = "testNetworkAgent6"
imput = Layers.layer4Reseave(myIP, directoryLocation, False)
Layers.layer4Send(imput[0], None, None, directoryLocation, "10.10.10.6")
