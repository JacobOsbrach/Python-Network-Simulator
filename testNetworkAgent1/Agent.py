import sys
import Layers
import pickle
from pathlib import Path

n = 0
myIP = "10.10.10.1"
directoryLocation = "testNetworkAgent1"
file = Path(directoryLocation + "/AgentSaveDataFile.txt")
if file.exists():
    with open(directoryLocation + "/AgentSaveDataFile.txt", "rb") as f:
        saves = pickle.load(f)
        for i in saves:
            if i[0] != "_":
                globals()[i] = saves[i]



imput = Layers.layer4Reseave(myIP, directoryLocation, False)
n += 1
Layers.layer4Send("", str(n), "10.10.10.3", directoryLocation, "10.10.10.1")



saves = {}
name, value = 0,0    
for name, value in globals().items():
    try:
        pickle.dumps(value)
        saves[name] = value
    except (TypeError, pickle.PicklingError):
        pass
    
with open(directoryLocation + "/AgentSaveDataFile.txt", "wb") as f:
    pickle.dump(saves, f)
