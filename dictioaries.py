#collection of multiple data stored in key value paitrs
#unordered
#enclosed in curly brckts{}
#keys are always strings while values any datatpe

my_dict={
    'name':'lakeysha k',
    'age':"10",
    'location':'westlands',
    'name':'kamathai'
}
print(my_dict)
print(type(my_dict))

#display values in dictionaries

print(my_dict['age'])
print(my_dict['location'])
print(my_dict['name'])

#adding new keys and values
my_dict['occupation']='software developer'
my_dict['id']=16876906
print(my_dict)

#updating values
my_dict['age']=30
print(my_dict)

#update location
my_dict['location']='Rongai'
print(my_dict)
#add address
my_dict['address']='lavington,chalbi road'
print(my_dict)

#remove items
my_dict
#clear
#copy
my_dict.copy()
#fromkeys
l=my_dict.fromkeys([1,2,3,4,5],'lakeysha')
print(l)
#get
print(my_dict.get('name'))
#items
print(my_dict.items())
#keys
print(my_dict.keys())
#pop
print(my_dict.pop('age'))
#popitem
my_dict.popitem() #removes last item
#values
my_dict.values()
#setdefault
my_dict.setdefault('occupation','software dev')
print(my_dict)