num = int(input("Enter a number: "))
sum = 0
for i in range(1, num+1):
    sum = sum + i
    if i != num:
        print(i, end=" + ")
    elif i == num :
        print(i, end=" = ")
print(sum)