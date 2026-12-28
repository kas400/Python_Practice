'''
using format() , create a sentence:
"My name is John and I am 25 years old."
by passing "John" and 25 as variables.

'''

Template = "My Name is {} and I am {} years old."

name = "John"
age = 25

sentence = Template.format(name,age)

print(sentence)     # format mathod 


print("\n")         # just for line gap

print(f"My Name is {name} and I am {age} years old.")   # print f method