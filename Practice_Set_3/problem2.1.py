'''
Given text = "Python Programming" , do the following:

1. Print the first 6 characters
2. Print the last 6 characters
3. Print every second character from the string

'''

text = "Python Programming"
print(text[0:6])    # print 0 to 7-1=6 
print(text[-6: ])   # Print Last 6 to Last
print(text[ : :2])  # Print Start to End with skipping 2-1=1 
print(text[ : :1])  # Print Start to End with skipping 1-1=0
