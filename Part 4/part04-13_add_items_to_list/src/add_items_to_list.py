# Write your solution here
list = []
count = int(input("How many items: "))
i = 1
number = 0
while(i <= count):
    number = int(input(f"Item {i}"))
    list.append(number)
    i+= 1
print(list)