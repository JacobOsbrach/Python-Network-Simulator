import sys

def gbap(imp,locInImp):
    return (ord(imp[locInImp//8])>>(7-(locInImp%8)))&1 if locInImp//8 < len(imp) else 0
def enumerateBits(imp,function):
    locInImp = 0      
    while locInImp//8 < len(imp):
        nextbyte = 0
        for i in range(7,-1,-1):
            nextbit = gbap(imp,locInImp) if locInImp//8 < len(imp) else 0/0
            function(nextbit,locInImp)
            locInImp += 1
def bufferToString(buf):
    ans = []
    for p, v in enumerate(buf):
        if p%8 == 0:
            ans.append(0)
        ans[-1] = ans[-1]|(v<<(7-(p%8)))
    return "".join(map(chr,ans))
buffer = []
#code VERRY loosly based on 3 blue 1 browns video https://www.youtube.com/watch?v=b3NxrZOu_CE

def huffmanEncode(data):
    global buffer
    buffer = []
    def bufferToOut(value,location):
        global buffer
        if location == 0:
            buffer.append(0)
            buffer.append(0)
            buffer.append(0)
        elif len(bin(len(buffer))) != len(bin(len(buffer)-1)):
            buffer.append(0)
        loc = len(buffer)
        buffer.append(value)
        if value:
            buffer[0] = buffer[0]^1
            fliploc = 1
            while loc > 0:
                if loc&1:
                    buffer[fliploc] = buffer[fliploc]^1
                    buffer[0] = buffer[0]^1
                loc = loc>>1
                fliploc = fliploc<<1
    enumerateBits(data,bufferToOut)
    #print("buffer =", buffer)
    return bufferToString(buffer)
fliplocation=0
badData = 0
def huffmanDecode(imp):
    global buffer
    global fliplocation
    global badData
    badData = 0
    fliplocation=0
    def logOnes(value,location):
        global fliplocation
        global badData
        if value:
            fliplocation = fliplocation^location
            badData = 1-badData
    enumerateBits(imp,logOnes)
    if badData == 0 and fliplocation != 0:
        return None
    #print("fliplocation =", fliplocation)
    #print("imp =", imp)
    imp = imp[:fliplocation//8]+chr(ord(imp[fliplocation//8])^1<<(7-(fliplocation%8)))+imp[fliplocation//8+1:]
    buffer = []
    def bufferToOut(value,location):
        global buffer
        if location > 1 and len(bin(location)) == len(bin(location-1)):
            buffer.append(value)
    enumerateBits(imp,bufferToOut)
    return bufferToString(buffer)

designatedSaveData = "AgentSaveData.txt"
with open("Agent1/testFile.txt", "r", encoding="utf-8") as file:
    fileToSend = file.read()

#print("outgoing data =", fileToSend)
imput = sys.stdin.read()
imput = huffmanDecode(imput[:5])
if imput == None:
    imput = fileToSend
imput = huffmanEncode(imput)
print(imput,end="")
