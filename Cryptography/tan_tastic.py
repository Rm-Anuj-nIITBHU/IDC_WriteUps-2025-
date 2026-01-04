import math
x=[0]*23
with open('/home/amit/Desktop/Workspace/IDC/coordinates.txt') as coordinates:
    c=coordinates.readlines()
    for i in range(23):
        x[i]=float(c[i])

for i in range(23):
    print(math.floor(abs(math.tan(x[i]))*1000)%256, end=" ")