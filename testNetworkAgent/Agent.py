import sys
imp = sys.stdin.read().split("\n")
line = int(imp[0])
message = "\n".join(imp[1:])
message = "".join([i for i in message if i != chr(0)])
print("hi")
print((line+1)%5)
print(message, end="")
