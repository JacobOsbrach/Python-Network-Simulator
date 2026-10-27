import Layers
import os

n = 0

myIP = "10.10.10.1"
myMAC = "00:00:00:00:00:01"
directoryLocation = globals()["__package__"]

imput = Layers.setup(myIP, myMAC, directoryLocation, globals())

discoverySent = Layers.longTermLoad(directoryLocation+"/discoverySentFile.txt", "False")

if os.environ.get("NETWORK_PHASE") == "discovery":
    if discoverySent == "False" and os.environ.get("DISCOVERY_AGENT") == "1":
        Layers.tairDown(
            imput[0], "", "10.10.10.5",
            directoryLocation, myIP, myMAC, globals()
        )
        Layers.longTermSave(directoryLocation+"/discoverySentFile.txt", "True")
    else:
        Layers.tairDown(
            imput[0], None, None,
            directoryLocation, myIP, myMAC, globals()
        )
else:
    n += 1
    Layers.tairDown(
        imput[0] + "| n = " + str(chr(64+n)),
        str(chr(64+n)),
        "10.10.10.5",
        directoryLocation, myIP, myMAC, globals()
    )