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

def toManChester(data):
    global buffer
    buffer = [0]*9
    buffer.append(0)
    buffer.append(0)
    buffer.append(0)
    buffer.append(1)
    buffer.append(1)
    buffer.append(1)
    def bufferToOut(value,location):
        global buffer
        #print(value,end="")
        if value:
            buffer.append(1)
            buffer.append(1)
            buffer.append(1)
            buffer.append(0)
            buffer.append(0)
            buffer.append(0)
        else:
            buffer.append(0)
            buffer.append(0)
            buffer.append(0)
            buffer.append(1)
            buffer.append(1)
            buffer.append(1)
    enumerateBits(data,bufferToOut)
    #print()
    for i in range(9):
        buffer.append(0)
    #print("buffer =", buffer)
    return bufferToString(buffer)

def fromManChester(data):
    global buffer
    buffer = []
    def bufferToOut(value,location):
        global buffer
        if value:
            buffer.append(1)
        else:
            buffer.append(0)
    enumerateBits(data,bufferToOut)
    #print("buffer =", buffer)
    for i in range(1,len(buffer)-1):
        if buffer[i-1] != buffer[i] and buffer[i] != buffer[i+1]:
            buffer[i] = buffer[i+1]
    #print("cleaned buffer =", buffer)

    last = buffer[0]
    length = 1
    onepip = []
    for i in buffer[1:]:
        if i != last:
            #print((length+1)//3, last, "'s from", length)
            for _ in range((length+1)//3):
                onepip.append(last)
            last = i
            length = 1
        else:
            length += 1

    for i in range((length+1)//3):
        onepip.append(last)
    #print("onepip =", onepip)
    
    i = 0
    while i < len(onepip):
        if onepip[i] == 0:
            i += 1
        else:
            i += 1
            break
    ans = []
    while i < len(onepip):
        ans.append(onepip[i])
        i += 2
    #print("ans =", ans)
    return bufferToString(ans)
def stripNullValues(data):
    ans = []
    off = True
    for i in data[::-1]:
        if ord(i) == 0 and off:
            continue
        off = False
        ans.append(i)
    return "".join(ans[::-1])
designatedSaveData = "AgentSaveData.txt"
#with open("Agent1/testFile.txt", "r", encoding="utf-8") as file:
#    fileToSend = file.read()
fileToSend = "TEST"
#print("outgoing data =", fileToSend)
imput = sys.stdin.read()
imput = fromManChester(imput)
#print("post Manchester imput =", imput)
#print("_"*30)
imput = huffmanDecode(imput)
#print("post huffman imput =", imput, len(imput), [ord(i) for i in imput])
#print("_"*30)
if imput == None:
    imput = fileToSend
imput = stripNullValues(imput)
print("post stripNullValues imput =", imput)#, len(imput), [ord(i) for i in imput])
#print("_"*30)
imput = huffmanEncode(imput)
imput = toManChester(imput)
print(imput,end="")

