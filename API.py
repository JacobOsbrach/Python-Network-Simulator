import subprocess
import sys
import random
import os
r = lambda x: int(random.random()*x)
programsInList = "/hearthbreakers.py"
designated = "messageBuffer.txt"



##f = open("testInputShortBackup.txt", "r")
##inputDump = f.read().split("\n")[::-1]
##N, M = map(int, inputDump.pop().split())
##ridge = list(map(int, inputDump.pop().split()))
##peps = []
##for i in range(M):
##    peps.append(list(map(lambda x: int(x), inputDump.pop().split())))


##def generateTest():
##    return """10 1
##0 6 2 1 0 0 2 0 6 8
##3 10"""#15

"""
compile_result = subprocess.run(
    ["g++", programTestSrc, "-std=c++17", "-o", programTestBin],
    capture_output=True,
    text=True
)
if compile_result.returncode != 0:
    print("COMPILE FAILED:")
    print(compile_result.stderr)
    sys.exit(1)
"""


#hearthbreakers
def generateTest():
    m = 1000
    stk = [r(m)+1]
    finish = []
    while len(stk):
        top = stk.pop()
        prop = r(100)
        if prop < 10:
            pass
        elif prop < 30 and top not in [1,2,3,4]:
            finish.append(top)
        elif top == 1:
            pass
        else:
            a = top//2
            b = top//2+(top%2)
            stk.append(a)
            stk.append(b)
    finish.sort()
    ans = f"{len(finish)}\n"
    ans += " ".join([str(i) for i in finish])
    return ans

"""#bridgebuilding
def generateTest():
    #n = r(99)+2
    #m = r(100)+1
    n = 100
    m = 100
    ans = f"{n} {m}\n"
    ans += " ".join([str(r(10)) for i in range(n)])
    ans += "\n"
    ans += "\n".join([(lambda a,b: f"{min(a,b)+1} {max(a,b)+1}")(r(n),r(n)) for i in range(m)])
    #ans += "\n".join([(lambda a,b: f"{min(a,b)+1} {max(a,b)+1}" if a != b else (f"{a+1} {b+2}" if b+1 < n else f"{a} {b+1}")))(r(n),r(n)) for i in range(m)])
    return ans
"""


for i in range(100):
    inp = generateTest()
    #print(inp)
    #print()
    result = subprocess.run(
        #[os.path.abspath(programTestBin)],
        [sys.executable, programTest],
        input=inp,
        capture_output=True,
        text=True
    )
    result2 = subprocess.run(
        [sys.executable, programCompair],
        input=inp,
        capture_output=True,
        text=True
    )

    expected = result2.stdout#.strip()
    try:
        actual = result.stdout#.strip()
    except Exception as e:
        print(f"Test {i}: FAIL")
        print("GAVE:")
        print(inp)
        print("Got Error:")
        print(e)
        #f = open("testInputShort.txt", "w")
        #f.write(inp)
    
    if actual == expected:
        if i % 10 == 0:
            print(f"Test {i}: PASS")

##            print("GAVE:")
##            print(inp)
##            print("Expected:")
##            print(expected)
##            print("Got:")
##            print(actual)
    else:
        print(f"Test {i}: FAIL")
        print("GAVE:")
        print(inp)
        print("Expected:")
        print(expected)
        print("Got:")
        print(actual)
        #f = open("testInputShort.txt", "w")
        #f.write(inp)
