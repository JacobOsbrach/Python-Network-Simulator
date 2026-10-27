import Layers
import os

myIP = "10.10.10.6"
myMAC = "00:00:00:00:00:06"
directoryLocation = globals()["__package__"]

imput = Layers.setup(myIP, myMAC, directoryLocation, globals())

old = Layers.longTermLoad(directoryLocation + "/outputFile.txt", "")
Layers.longTermSave(directoryLocation + "/outputFile.txt", old + "\n" + str(imput[3]))

discoverySent = Layers.longTermLoad(
    directoryLocation + "/discoverySentFile.txt", "False"
)

if (os.environ.get("NETWORK_PHASE") == "discovery"
        and discoverySent == "False"
        and os.environ.get("DISCOVERY_AGENT") == "6"):
    Layers.tairDown(
        imput[0],
        "",
        "10.10.10.5",
        directoryLocation,
        myIP,
        myMAC,
        globals()
    )
    Layers.longTermSave(directoryLocation + "/discoverySentFile.txt", "True")
else:
    Layers.tairDown(
        imput[0] + "| reseaved " + str(imput[3]),
        None,
        None,
        directoryLocation,
        myIP,
        myMAC,
        globals()
    )