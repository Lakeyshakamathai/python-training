my_name="Lakeysha K"
print(my_name.lower())#converts strings to lowercase
print(my_name.upper())#converts strings to uppercase
#print(my_name.center(4))
x="   strip method  "
print(x)
x=x.strip()#removes spaces on the string
print(x)
my_name="Lakeysha K"
my_name=my_name.replace("k","kamathai")
print(my_name)


#clean first_name="  aLEx  "
first_name="aLEx"
first_name=first_name.strip()
first_name=first_name.lower()
print(first_name)


#clean sentense1="  pYthoN PROGramming   " to "JAVA PROGRAMMING"
sentense1="   pYthoN PROGramming   "
sentense1=sentense1.strip()
sentense1=sentense1.replace("pYthoN","java")
sentense1=sentense1.upper()

print(sentense1)


# .count=> counts the number of appearance of a character

main= "Python Programming"
print(main.count("P"))


# .split=> used to split strings with a specified character= creates 
main="python programming"
print(main)
x=main.split()
print(x)


#len() is used to count the numbers in the string
print(len(main))

