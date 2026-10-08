import Layers

myIP = "10.10.10.4"
myMAC = "00:00:00:00:00:04"
directoryLocation = globals()["__package__"]
imput = Layers.setup(myIP, myMAC, directoryLocation, globals())
old = Layers.longTermLoad(directoryLocation+"/outputFile.txt", "")
Layers.longTermSave(directoryLocation+"/outputFile.txt", old+"\n"+str(imput[3]))
Layers.tairDown(imput[0]+"| reseaved "+str(imput[3]), None, None, directoryLocation, myIP, myMAC, globals())
