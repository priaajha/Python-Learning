# without functions thats why the loc is long

a=5
b=10
sum=a+b
print(sum)
#more lines of code
a=78
b=108
sum=a+b
print(sum)
#more lines of code
a=52
b=14
sum=a+b
print(sum)

# with funtion
# These are same method but by help of functions we use this for reducing
# the redundency of code  which is very imp

def cal_sum(a,b):
    sum=a+b
    print(sum)
    return sum
cal_sum(5,10)  
cal_sum(78,108)  
cal_sum(52,14)  

def calc_sum(a,b):                       #parameters
    return(a+b)
sum=calc_sum(40912,5789)                #function call: (arguments)
print(sum)

#no value function

def print_hello():
    print("hello")
print_hello()
print_hello()
print_hello()
print_hello()
print_hello()
print_hello()

def print_hello():
     print("hello")
output=print_hello()      #output is none
print(output)

#Avg of 3 numbers

def calc_avg(a,b,c):
    sum=a+b+c
    avg=sum/3
    print(avg)
    return(avg)

calc_avg(95,92,98)

#Types of functions
#1) BUILT IN functions      2) USER DEFINED function

print("shree radhe",end=" ")  #sep= " "
print("hare krishna")         #end="\n"

print(len)

print(range)

print(type)

#______________DEFAULT PARAMETERS___________
def cal_prod(a,b=2):

    print(a*b)
    return(a*b)
cal_prod(1)

#----------------------wap q1-----------------

cities=["delhi","mumbai","lucknow","chennai","pune"]
heroes=["Hanuman","thor","iron man","caption america"]
#----------------------------------1
def print_len(list):
    print(len(list))

print(len(cities))
print(len(heroes))

#-----------------------------------2
print(heroes[0], end=" ")
print(heroes[1], end=" ")

def print_len(list):
    print(len(list))

# print_len(cities)
# print_len(heroes)
def print_list(list):
    for item in list:
        print(item, end="  ")

print_list(heroes)
print_list(cities)

#_______________________________________wap q3_________
#THE BASIC LOGIC OF FACTORIAL
n=5
fact=1
for i in range(1,n+1):
    fact *=i
print(fact)  

#NOW WITH FUNCTIONS AND LOOPS
n=5
def cal_fact(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
        print(fact)

cal_fact(6) 
#________________________________q4 wap_________________

def converter(usd_val):
    inr_val=usd_val*83
    print(usd_val, "usd=", inr_val, "INR")
converter(73)

#____________________________RECURSION_________________
#recursive function

def show(n):
    if(n==0):               #base case=condition
        return
    print(n)
    show(n-1)
    print("END")
show(5)

def fact(n):
    if(n==1 or n==0):
        return 1
    return fact(n-1)*n
print(fact(4))
#____________________________________________wap 1
def calc_sum (n):
    if(n==0):
        return 0
    return calc_sum(n-1) + n
sum=calc_sum(10)
print(sum)
#_______________________________________wap 2
def print_list(list,idx=0):
    if(idx==len(list)):
        return
    print(list[idx])
    print_list(list,idx+1)

fruits=["apple","mango","chickoo","banana"]
print_list(fruits)