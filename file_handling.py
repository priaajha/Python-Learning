f=open("demo.txt","r")
data=f.read(5)
print(data)
# print(type(data))
f.close()

f=open("demo.txt","r")
line1 = f.readline()
print(line1)
line2 = f.readline()
print(line2)
f.close()

f=open("demo.txt","w")
f=open("demo.txt","a")
f.write("\n after that nodejs")
f.close()

f=open("demo.txt","a+")
f.write("hey")
print(f.read())
f.close()
 
with open("demo.txt","r") as f:             #as=alias
    data = f.read()
    print(data)          #with k sth close ni krne automatically ho jayega

with open("demo.txt","w") as f:
    f.write("new data")

import os

#import tensorflow  #<< ye module install nhi h isilie pip install krna pdega also pip3 install tensorflow

import os
#os.remove("sample.txt")
#__________________________________q1 wap
with open("practice.txt","w") as f:
    f.write("Hii everyone\nwe are lerning File I/O\n")
    f.write("using Java.\nI like programming in java.")

#_____________________________________q2 waf
with open("practice.txt","r") as f:
    data = f.read()

new_data = data.replace("java","python")
print(new_data)

with open("practice.txt","w") as f:
    f.write(new_data)

def check_Word():
    Word="xlearning"
    with open("practice.txt","r") as f:
         data = f.read()
         if(data.find(Word)) !=-1:
           print("found")
         else:
           print("not found")

def check_for_line():
    word="pyq"
    data=True
    line_no = 1
    with open("practice.txt","r") as f:
        while data:
            data = f.readline()
            if(word in data):
                print(line_no)
                return
            line_no += 1

    return -1
            
print(check_for_line())

with open("numbers.txt", "w") as f:
    f.write("1,2,45,55,86,76")

count = 0
with open("numbers.txt","r") as f:
    data=f.read()
    print(data)

    num = ""
    for i in range(len(data)):          # aam zindagi
        if(data[i] == ","):
            print(int(num))
            num =""
        else:
            num +=data[i]

    nums = data.split(",")               # mentos zindagi
    for val in nums:
        if(int(val)%2== 0):
            count += 1

print(count)