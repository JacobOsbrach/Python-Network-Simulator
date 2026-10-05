

import Layers

n = 0

myIP = "10.10.10.3"
myMAC = "00:00:00:00:00:03"
directoryLocation = globals()["__package__"]
imput = Layers.setup(myIP, directoryLocation, globals())

n += 1

Layers.tairDown(imput[0]+"| n = " + str(n), str(n), "10.10.10.4", directoryLocation, myIP, globals())
#Layers.tairDown(imput[0]+"| n = " + str(n), None, None, directoryLocation, myIP, globals())

