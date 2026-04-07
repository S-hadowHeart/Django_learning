n = 5
pattern = " " * (n+3) 
pattern = pattern + str(1)
mid = 3
print(pattern)
for i in range(2,n):
    space = " "*((n*2)-(i+i))
    pattern = space + str(i)
    pattern = pattern + (" " * (mid-2)) + str(mid) + (" "*(mid-2)) + str(i)
    mid = mid+2
    print(pattern)

pattern= ""

for i in range (n , (n+n)):
    pattern = pattern + str(i) + " "
for j in range ((n+(n-2)),(n-1),-1):
    pattern = pattern + str(j) + " "
print(pattern)