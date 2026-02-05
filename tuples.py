# tuples data structure used to store multiple items of diff data types
# enclosed w brackets()
#are ordered
#imutable cannot be changed or muted fixed data
students=('lakeysha','kamathai','ropy','khadija','janet')
print(type(students))
print(students)

print(students[2])
#convert tuple to a list

students=list(students)
print(type(students))

students[2]='kevin'
print(students)

#covert list to tupple using tupple()

students=tuple(students)
print(type(students))

#add obtw kadia ad aet
students=list(students)
print(type(students))

students.insert(4, "john")
print(students)


students=tuple(students)
print(type(students))

days = ("monday","tuesday","wednesday","thursday", "friday","saturday","sunday")
#1. Find wednesday using an index
#2. Using a function a find the length of the tuple.
#3. Replace Thursday with Thur

print(days[2])
print(len(days))



days=list(days)
days[3]='Thur'
print(days)
days=tuple(days)
print(type(days))