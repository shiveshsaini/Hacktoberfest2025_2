n = int(input())
 
a = n
m = 0
b = n
 
while b>0:
    m += 1
    b = b//10
 
c = int(str(a)[0])
 
d = (c+1)*(10**(m-1 ))
 
print(d-n)
