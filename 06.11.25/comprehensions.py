
liste_str = ["10", "20", "30", "40", "50", "60"]
liste = []
for i in liste_str:
    liste.append(int(i))

liste2 = [
    int(i) 
    for i in liste_str
]

print(liste_str)
print(liste)
print(liste2)

liste3 = [i for i in liste if i > 30]

liste4 = []
for i in liste:
    if i > 30:
        liste4.append(i)

print(liste3)
print(liste4)

liste_a = ["apple", "banana", "cherry"]
liste_b = [12, 15, 18]

dict_a = {fruit: price for fruit, price in zip(liste_a, liste_b)}

dict_a2 = {}
for fruit, price in zip(liste_a, liste_b):
    dict_a2[fruit] = price

print(dict_a)
print(dict_a2)

for z in zip(liste_a, liste_b):
    print(z)


set_a = {i for i in range(10)}

table = [[i * j for j in range(1, 11)] for i in range(1, 11)]

table2 = []
for i in range(1, 11):
    row = []
    for j in range(1, 11):
        row.append(i * j)
    table2.append(row)

print("table:")
for row in table:
    print(row)

print("table2:")
for row in table2:
    print(row)


