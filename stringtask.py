name="  JOHn  ."
name=name.replace('.',' ')
name=name.strip()
name=name.lower()
print(name)



sentence_one="The Dog Breed is German Shepherd"
Breed=sentence_one[8:23]
print(Breed)

sentence_two ="Defeats for the Clinton forces, this was her moment of triumph"
forces=sentence_two[16:30]
print(forces)


first_name=" joh.n"
first_name=first_name.strip()
first_name=first_name.replace('.','')
print(first_name)

last_name="  Do,e"
last_name=last_name.strip()
last_name=last_name.replace(',','')
print(last_name)
print(first_name +' '+ last_name)

r='["E","W","C"]'
r=r.replace('[','')
r=r.replace('"','')
r=r.replace(',','')
r=r.replace(']','')
print(r)

#slice can be used
r=r[2:11]
r=r.replace('"','')
r=r.replace(',','')
print(r)


#.Split the below sentence using a semicolon i.e ; And display length of the result.
text="The lazy dog;ran fast;it hit the wall."
#print(text.split(";"))

text=" The lazy dog;  ran fast;  it hit the wall"
text=text.split(";")
print(text)
print(len(text))





                
