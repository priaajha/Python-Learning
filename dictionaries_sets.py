#________________________DICTIONARY____(key-value)_________________________________________

dict = {
   "Name":"Priya",
   "gender":"female",
   "age":20,
   "course":"btech",
    "marks" : {
       "phy":89,
       "chem":90,
       "math":78
   }
}

print(dict["marks"]["math"])                                    #nested dict

print(type(dict))                                               #type

null_dict={}                   
null_dict["done"]="check"
print(null_dict)                                                #null dict

dict2 = {        
   "place":["vrindavan","barsana","gokul","mathura"],          #list
   "river":("ganga","yamuna","saraswati"),                     #tuple
   "essentials":"baansuri",                                   # string
   "number":108                                              #  int
}

dict2["essentials"]="sudarshan"                                # mutable
print(dict2)

#---------------------------------------------DICT METHODS-----------------------------

print(dict.keys())                                              #keys
print(len(list(dict.keys())))                                   #length, typecaste to list, keys
print(list(dict.values()))                                     # values in form of list

pair=list(dict.items())
print(pair[0])                                                  #return pair in form of list

#print(dict["Name2"])                                              #return value with error
print(dict.get("Name2"))                                          #return value with no error(none)

new_dict = {"Name":"Roshan","gender":"male"}
dict.update(new_dict)
print(dict)

#__________________________________________________SETS_____(unique, immutable, unordered)_____________________________________________

collection={1,2,2,2,"world","radhe","krishna",4}              #ignores multiple value

print(collection)                         
print(type(collection))
print(len(collection))                                       #len 6

collection={}                                               #// empty dictionary
print(type(collection))                                    # for dictionary\\
collection=set()                                           # //empty sets
print(type(collection))                                     #for set \\   

#---------------------------------------SETS common methods------------------------------------------

set={1,2,3,4,3,2,5}
set2={4,5,6,7,8,4,6}

set.add(9)
set.add(("hello","world"))                                 
#set.add(["hello","world"])    #GIVES ERROR AS LIST IS MUTABLE(immutable is hashable{string,tuple,float}& mutable is unhashable{list,dict,set})
set.remove(5)

set.pop()                      #pop random values 
set.pop()                      #diff both times

print(set2.union(set))

print(set2.intersection(set))

#___________q1 wap______________________________________

dict={
   "table":["a piece of furniture","list of facts & figures"],             #2 key value(use tuple or list)
   "cat":"a small animal"
}
print(dict)

#_________________q2 wap___________________________________

subject={"python","java","c++","javascript","java","python","java","c++","c"}
print(len(subject))
#____________________q3 wap_____________________

marks={}

x=int(input("phy: "))
marks.update({"phy" : x})

y=int(input("chem: "))
marks.update({"chem" :y })

z=int(input("math: "))
marks.update({"math" : z })
print(marks)
#________________________q4 wap_______________

set={90,"90.0"}            #method 1
print(set)

set={
   (int,90),
   (float,9.0)
}
print(set)                 #method 2