#r+
f=open("abcd.txt",'r+')
print(f.read())
print(f.tell())
f.seek(15)
print(f.tell())
f.write("\n I am from Java Full Stack")

#w+
with open("abcd.txt",'w+')as f:
    f.writelines(["I am good in JAVA","\n I am good in DSA"])
    print(f.tell())
    f.seek(0)
    d=f.read()
    print(d)

#a+
f=open("abcd.txt",'a+')
print(f.tell())
f.seek(0)
print(f.read())
f.write("\n CSK")