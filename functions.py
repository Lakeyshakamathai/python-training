def hello():
    print('hello world !')

hello()

def area_triangle():
    base=10
    height=12
    area=0.5*base*height
    print(area)

area_triangle()


#calculate area of a circle
#without function
pie=22/7
radius=55
area=2*pie*radius
print(area)

#with function
def circle():
    pie=22/7
    radius=55
    area=2*pie*radius
    print(area)
circle()


def circle(r):
    pie=22/7
    area=pie*r*r
    print (area)
circle(7)
circle(30)


#create a function that check if number is even or odd 
 
def check_number(num): 
  if num%2==0:
    print('even')
  else:
    print('odd')

check_number(10)
check_number(45)
