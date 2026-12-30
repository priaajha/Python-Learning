#____________________________________LIST________(mutable)_______________________________
marks=[99.6,"ram",56.7,82,89.4,98.0]
print(len(marks))         #length
print(marks[1])           #indexing
marks[1]="shyam"
print(marks)              #inserting
print(marks[-6:-4])       #slicing
#________________________________________LIST METHODS__________________________
list=[2,3,6,1,0,0]
list.sort()               #SORTING (ascending order)
print(list)
list.sort(reverse=True)   #sorting (descending order)
print(list)
list.append(5)            #Append  (last me add)
print(list)
list.remove(3)            #Removing any elem from list
print(list)
list.pop()                #Remove elem from last
print(list)
list.insert(3,4)          #Inserting value
print(list)
list.reverse()            #Reverse
print(list)
#______________________________________________TUPLE_(IMMUTABLE)_______________
tup=(34,78,54,69,82)
print(type(tup))    
#tup[0]=5                  #show error because it is immutable like string
tup=()
print(tup)
print(type(tup))          #print empty tuple
tup=("radha",)            #if (,) is not written then its not tuple type so (,) is neccessary for tuple
print(tup)
print(type(tup))
print(tup[1:4])
#_________________________METHODS OF TUPLE________________________
tup=(5,7,0,9,0)
print(tup.index(7))       #tells about the index place
print(tup.count(0))        #counts the el
#_______________________________________________________________q1 wap_____________________________
a=(input("Enter fav movie 1: "))
b=(input("Enter fav movie 2: "))
c=(input("Enter fav movie 3: "))
print([a,b,c])
#_________________________________________q2 wap_________(palindrome)____________________
list=[1,2,3,2,1]
copy_list=list.copy()
copy_list.reverse()
if(copy_list==list):
   print("IT IS A PALINDROME")
else:
   print("NOT PALINDROME")        #pallindrome(copy and reverse)
#-----------------------------------------------------------------------------q3 wap (count)----------------------
tup=["C","D","A","A","B","B","A"]
print(tup.count("A"))
tup.sort()
print(tup)