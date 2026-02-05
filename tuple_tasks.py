#numbers = (10, 20, 30, 40, 50)Add 60 to the end,Replace 30 with 35.
numbers=(10,20,30,40,50)
numbers=list(numbers)
numbers.append(60)
numbers=tuple(numbers)
print(numbers)

numbers=list(numbers)
numbers[2]=35
numbers=tuple(numbers)
print(numbers)

#values = (15, 5, 30, 25, 10) arrange the elements in ascending order.
values=(15,5,30,25,10)
values=list(values)
values.sort()
values=tuple(values)
print(values)

#fruits = ("apple", "banana", "cherry", "banana", "mango", "banana")
#Count occurrences of "banana",Remove all occurrences of "banana".
fruits = ("apple", "banana", "cherry", "banana", "mango", "banana")
fruits=list(fruits)
print(fruits.count('banana'))

fruits.remove("banana")
fruits.remove("banana")
fruits.remove("banana")
fruits=tuple(fruits)
print(fruits)

#names = ("Alice", "Bob", "Charlie", "David") Reverse the order of elements using sort method
names = ("Alice", "Bob", "Charlie", "David")
names=list(names)
names.sort(reverse=True)
names=tuple(names)
print(names)

#colors = ("red", "blue", "green")add "yellow" at index 1,Extend with ["purple", "orange"]
colors = ("red", "blue", "green")
colors=list(colors)
colors.insert(1,'yellow')
print(colors)
new_colors=["purple","orange"]
colors.extend(new_colors)
colors=tuple(colors)
print(colors)




