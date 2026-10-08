import Layers

n = 0

myIP = "10.10.10.1"
myMAC = "00:00:00:00:00:01"
directoryLocation = globals()["__package__"]
imput = Layers.setup(myIP, myMAC, directoryLocation, globals())

n += 1

Layers.tairDown(imput[0]+"| n = " + str(chr(64+n)), str(chr(64+n)), "10.10.10.6", directoryLocation, myIP, myMAC, globals())

