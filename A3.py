a = int(input("Enter a value:"))
b = int(input("Enter a value 2:"))
c = int(input("Enter a value 3:"))
avg = (a + b + c) / 3
print("avg =",avg)
if avg > a and avg > b and avg > c:
    print(avg,"is greater than",a,b,c)
elif avg > a and avg > b:
    print(avg,"is greater than",a,b)
elif avg > a and avg > c:
    print(avg,"is greater than",a,c)
elif avg > b and avg > c:
    print(avg,"is greater than",b,c)
elif avg > a:
    print(avg,"is greater than",a)
elif avg > b:
    print(avg,"is greater than",b)
elif avg > c:
    print(avg,"is greater than",c)
else:
    print("Invalid input")