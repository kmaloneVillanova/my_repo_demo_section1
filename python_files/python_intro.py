print("hello world!")

# single line comment

'''
one line
two line
three lines
'''

# x=100
# y=11
# z=10

x = 100
y = 10.1
x = "hello"
print(x)

# Math operators
x = 100
y = 3
z = x // y
print(z)
# z = int(z)
# print(z)

min_val = min(10,1)
print(min_val)
raised = pow(2,4)
raised = 2**4
print(raised)

if x<0:
    print("negative")
else:
    print("positive")

if x<0 and y<0:
    print("negative")

if x<0 or y<0:
    print("one negative")

if x<0:
    print("negative")
elif y<0:
    print("negative")
else:
    print("positive")

counter=0
while counter<10:
    print(counter)
    counter+=1

a_list=[1,2,3,4,5]

for i in range(5):
    print(i,a_list[i])

for i in range(1,len(a_list)):
    print(i,a_list[i])

for i in range(len(a_list)-1, -1,-1):
     print(i,a_list[i])

for i,val in enumerate(a_list):
    print(i,val)

print()

for value in a_list:
    print(value, end=" ")
print()

def hello_world():
    print("hello world!")
hello_world()

def hello(name="Jack"):
    print("Hello",name)
hello("Bob")
hello()

full_name="Kathleen Malone"
first=full_name[0]
last=full_name[-1]

first_name=full_name[:8]
print(first_name)
last_name=full_name[9:]
print(last_name)

