count=1                         #initialization
while count<=5:
   print("hello")
   count+=1                    #condition statement
   print(count)

i=5                              #initialization
while i<=5:
   print("hello")
   i+=5                         #condition statement

i=1
while i<=1000:
   print("RADHA",i)
   i+=1                         #condition statement

#print number(5-1,1-5)

i=5
while i>=1:
   print(i)
   i-=1                            #condition statement
   print("loop ended")

#numbers from 1 to 100
i=1
while i<=100:
   print(i)
   i+=1                             #condition statement

#numbers from 100 to 1
i=100
while i>=1:
   print(i)
   i-=1

#Table n
n=int(input("Enter no. "))
i=1
while i<=10:
   print(n*i)
   i+=1

#_____print list_______
num=[1,4,9,16,25,36,49,86,81,100]
i=0   
                                          #initialization
#Traverse
while i<len(num):
   print(num[i])
   i+=1                                       #condition statement
#__________search for a num___________________
num=(1,4,9,16,25,36,49,86,81,100,36)
i=0                                                #initialization
x=36
while i<len(num):
    if(num[i]==x):
        print("found")
    else:
        print("not found")
    print(num[i])
    i+=1
i=1
while i<=5:
    print(i)
    if i==3:
     break
    i+=1
print("end of loop")
num=(4,9,16,2,36,49,64,81,100)
x=36
i=0
while i<len(num):
    if(num[i]==x):
        print("num found",i)
        break
    else:
        print("not found")
    i+=1  

#continue
i=0
while i<=5:
    if (i==3):    
         i+=1
         continue
    print(i)
    i+=1
i=1
while i<=10:
    if(i%2 !=0):
        i+=1
        continue
    print(i)
    i+=1

#for loop

nums=(1,2,3,4,5)
for num in nums:
    print(num)

str=("radha krishna")
for char in str:
    if(char=="i"):
        print("found")
        break
    print(char)
else:
    print("end")

#-------------q1 wap
list=[1,4,9,16,25,36,49,64,81,100]
for el in list:
    print(el)
#____________________q2 wap
tup=(1,4,9,16,25,36,49,64,81,100,36)
x=36
idx=0
for el in tup:
    if(el==x):
        print("el found",idx)
        break
    idx+=1

#----------------------------RANGE
for i in range(1,10,2):
     print(i)
#---------------------q1 wap

for i in range(101):
    print(i)

for i in range(100,0,-1):
     print(i)

n=int(input("enter num: "))
for i in range(1,11):
    print(n*i)
#-----------------------PASS
for i in range(5):
    pass
if i>5:
    pass
print("some useful work")

#-------------------------------loops q1  sum
n=6
sum = 0                   # |sum=0
for i in range(1,n+1):    # |i=1
    sum+=i                # |while i<=n:
print("sum=",sum )        # |    sum+=1
                          # |    i+=1

#----------------------------loops q2  factorial
n=6
fact=1
i=1
while i<=n:
    fact*=i
    i+=1
print("Factorial:",fact)
n=5
fact=1

for i in range(1,n+1):
    fact*=i

print("factorial: ",fact) 