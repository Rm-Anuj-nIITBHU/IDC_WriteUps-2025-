u=int("0xc0ffee12", 16)
var1=[18, 6, 20, 8, 11, 12, 14, 13, 16, 7, 10, 3, 15, 17, 4, 1, 2, 19, 5, 0, 9]
var2=[21, 57, 210, 209, 73, 239, 22, 187, 236, 203, 14, 243, 220, 187, 251, 175, 11, 195, 62, 224, 6]

flag=[chr(0)]*21

for i in range(20):
    u=(u << 7 ^ u)&0xFFFFFFFF
    u=(u ^ u >> 5)&0xFFFFFFFF
    u=(u * 8 ^ u)&0xFFFFFFFF
    flag[var1[i]]=chr(var2[i]^(u&0xFF))

print("".join(flag))