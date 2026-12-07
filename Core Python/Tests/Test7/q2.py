
# Take list of strings as input

n = int(input("Enter number of strings: "))

lst = []

for i in range(n):
    s = input("Enter string: ")
    lst.append(s)

# Convert strings into uppercase using list comprehension

new_lst = [s.upper() for s in lst]

print("Original List:", lst)
print("Uppercase List:", new_lst)
