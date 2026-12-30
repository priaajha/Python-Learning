#____________________________SLICING__________________________________________________________
str1 = ("Hare Krishna")
print(str1[5:8])                               #INDEXING
str2 = ("Radhe Radhe")
print(str2[-7:-2])                             #(-ve)index

#_________________________STRING FUNCTIONS____________________________________________________

str = ("we bare bears")
print(len(str))                                #LENGTH OF STRING
print(str.count("b"))                          #RETURNS 1ST INDEX OF FIRST OCCURRENCE
print(str.capitalize())                        #1ST CHAR CAPATALIZE
print(str.replace("bears", "pandas"))          #REPLACE
print(str.endswith("bears"))                   #TRUE/FALSE LAST STATEMENT
print(str.find("bear"))                        #FIND INDEX
#------------------------------------------------------------------------------------------
name = input("Enter your name: ")
print("length of your name is: ", len(name))
str = "$$$$$$$"
print(str.count("$"))
#_____________________________CONDITIONAL STATEMENT__________________________________________
Color=input("ENTER TRAFFIC COLOR: ")
if(Color=="red","RED"):
   print("STOP")                     #indentation
elif(Color=="yellow","YELLOW"):
   print("LOOK")
elif(Color=="green","GREEN"):
   print("GO")
else:
   print("LIGHT IS NOT WORKING")
#----------------------------------------------------------------------------
marks=int(input("Enter Marks: "))
if(marks>=90):
   GRADE = "A"
elif(marks<=90 and marks>=80):
   GRADE = "B"
elif(marks<=80 and marks>=70):
   GRADE = "C"
elif(marks<=70 and marks>=60):
   GRADE = "D"
else:
   GRADE = "E"

print("Grade of student", GRADE)
#----------------------------------NESTED LOOP---------------------------
age=int(input("Enter age: "))
if (age>=18):
   if(age>=80):
       print("can not drive")
   else:
       print("can drive")
else:
    print("can not drive")
#__________________________________________q1____WAP___________________________________________
num=int(input("Enter a number: "))
if(num%2==0):
   print("Entered number is even")
else:
   print("Entered number is odd")
#-------------------------------------- ---q2----wap--------------------
a=int(input("Enter num1: "))
b=int(input("Enter num2: "))
c=int(input("Enter num3: "))
d=int(input("Enter num4: "))
if(a>=b and a>=c and a>=d):
   print("num1 is GREATEST",a)
elif(b>=c and b>=d):
   print("num2 is GREATEST",b)
elif(c>=d):
   print("num3 is GREATEST",c)
else:
   print("num4 is GREATEST",d)
#-----------------------------------------q3----wap---------------
a=int(input("Enter a number: "))
if(a%7==0):
   print("Multiple of 7")
else:
   print("Not numltiple of 7")