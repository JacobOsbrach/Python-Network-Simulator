import sys
import Layers

myIP = "10.10.10.1"
directoryLocation = "testNetworkAgent1"
imput = Layers.layer3Reseave(myIP, directoryLocation, False)
Layers.layer3Send("", "test", "10.10.10.3", directoryLocation, "10.10.10.1")
