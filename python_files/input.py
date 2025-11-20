name=input("Enter your name")
print("Hello",name)

try:
    num=int(input("Enter a number"))
    print(num)
    num=num*2
    print(num)
except:
    print("You did not enter a number.")

with open("movies.txt") as file:
    for line in file:
        print(line.strip())

with open("heights.txt") as file:
    for line in file:
        print(line.strip())
        info = line.strip().split()
        print(info)
        print(f"{info[0]} {info[1]} is {int(info[2])} inches tall")
        print(info[0],info[1],"is",int(info[2]),"inches tall")

