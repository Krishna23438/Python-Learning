f = open("./File_operations/sample.txt",'r')# file objects

data = f.read()
print(data)

f.close()# we have to explicitely close our file after the operation to protect it from alteration 