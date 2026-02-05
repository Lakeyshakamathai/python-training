my_list=['bananas','berries','mangoes',100,200,300,True,False]
print(my_list[0])
print(type(my_list))
print(my_list[3:6])

#create a list of days of the week .Print the day today using an index
Days_of_the_week=['Mon','Tue','Wed','Thur','Fri','Sat','Sun']
print(Days_of_the_week[2])

content=['mon','tue',['jan','feb','may'],'wed',['nov','oct','dec'],'thur','fri']
#feb
print(content[2][1])
#may
print(content[2][2])
#oct
print(content[4][1])

#update items in a list


content=['mon','tue','wed','thur','fri']
content[4]='friday'
print(content)

content[0]='monday'
print(content)

content[3]='thursday'
print(content)

#list methods
#append()used to add an item at the end of the list
content.append('sat')
print(content)

#insert()adds a specific item at a specified index
content.insert(1,'jan')
print(content)

#sort()sorts list in a certain order
vowels=['a','i','u','o','e']
numbers=[10,5,6,90,50,1]
vowels.sort()
numbers.sort(reverse=True)
print(numbers)

#clear()used clear all items in a list
numbers.clear()
print(numbers)

#extend()extends a list w another list
vowels=['a','e','i','o','u']
numbers=[10,20,30,60,65,4]
vowels.extend(numbers)
print(vowels)


#pop()used to remove within a list of a given index
numbers=[10,5,6,99,50,1]
numbers.pop(2)
numbers.pop()
print(numbers)

#remove() specific item
numbers=[10,5,6,99,50,1]
numbers.remove(50)
print(numbers)

#count counts the appearance of an tem in a list
numbers=[10,5,6,99,0]
print(numbers.count(50))

#copy()returns a shallow copy
x=numbers.copy()
print(x)

#reverse reverses the list
numbers.reverse()
print(numbers)

#membership in checkm if item is in a list
numbers=[10,5,6,90,50,1,50]
print(10 in numbers)