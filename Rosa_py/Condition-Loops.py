# Conditions and Loops

"""
a = 42
if a < 10:
  print ('the number is less than 10')
else:
  print ('the number is greater or equal to 10') # Basic if/else loop

greetings = 1
while greetings <= 3:
  print ('Hello! ' * greetings)
  greetings = greetings + 1  # Basic while loop
"""

"""names = ['Alice', 'Bob', 'Charley']
for name in names:
  print ('Hello, ' + name)
  
for name in names[0:1]:
    print ('fuck you, ' + name) # Basic for loop"""

#  if you want to repeat an action exactly n times
n = 10
for i in range(n):
  print (i)  # prints 0 to 9

#for i in range (5, 12)..# prints 5 to 11

# Rosalind problem - Sample
"""total = 0

for num in range (100, 200):
  if num % 2 == 1:  # checks if the number is odd
    total += num
print (total)  # prints 7500 (a total of all the odd numbers between)"""

#Rosalind Problem
ini4 = 0

for num in range (4848, 8960):
  if num % 2 == 1:
    ini4 += num
print (ini4)
