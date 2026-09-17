import sys
import Layers

myIP = "10.10.10.6"
directoryLocation = "testNetworkAgent6"
imput = Layers.layer3Reseave(myIP, directoryLocation, False)
Layers.layer3Send(imput[0], None, None, directoryLocation, "10.10.10.6")
