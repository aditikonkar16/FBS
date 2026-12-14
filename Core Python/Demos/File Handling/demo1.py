#read-it reads the text which is present in txt file.
f=open("abc.txt",'r')
d=f.read()
d=f.readline()
d=f.readlines()
print(d)

# write- in write the old one vanishes and it prints new whatever we print in this function
f=open("abc.txt",'w')
f.write("We are from FBS")
f.writelines(["We are from Pune \n","We work as an DA in FBS"])

#append- in append the old one stays and it prints the new on to.
f=open("abc.txt",'a')
f.write("\n I am added due to append function")
try:
    with open("abc.txt",'r')as f:
        print(f.read())
except Exception as e:
    print(e)