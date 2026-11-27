# Strings and Lists

tea_party = ['March Hare', 'Hatter', 'Dormouse', 'Alice']
# print (tea_party[2])


tea_party[1] = 'Cheshire Cat'


# You can also add items to the end of an existing list by using the function append()
tea_party.append('Jabberwocky')
print (tea_party)

""" If you need to obtain only some of a list, you can use the notation list_name[a:b] to get only those from index a up to but not including index b.
For example, tea_party[1:3] returns Cheshire Cat, Dormouse, not Cheshire Cat, Dormouse, Alice. This process is called "list slicing". """

"""
a = 'flimsy'
b = 'miserable'
c = b[0:1] + a[2:]
print (c)
"""

# Rosalind Problem
# Sample text
s = "HumptyDumptysatonawallHumptyDumptyhadagreatfallAlltheKingshorsesandalltheKingsmenCouldntputHumptyDumptyinhisplaceagain."
a = s[22:28]
b = s[97:103]
print (a + ' ' + b)

# Problem

s = "lFZRYDHbj906UhlrLsyB5OCsLSajH0XGQuerquedulacLwgH3G0p8SEcb1ghErFad0859GltgAZmSDM5Fq5reUtNJHBYI582BqFhemionusEeLC2KCyTGzKMr3XHpkeJNgx3q0s0YH1j1qTHQDPzp37dDVIduYeQbgsyGty0hR10yEfo."
a = s[32:43]
b = s[99:107]
print (a + ' ' + b)

# Output = Querquedula hemionus
