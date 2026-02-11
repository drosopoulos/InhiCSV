import csv
from itertools import product

print("\n###ΑΡΧΗ ΠΡΟΓΡΑΜΜΑΤΟΣ###")

a = input("\nΑριθμός δειγμάτων βακτηρίων: ")
bacteria = []

for i in range(int(a)):
    val = (input(f"Δείγμα {i+1}: "))
    bacteria.append(val)


print (bacteria)


b = input("Αριθμός δειγμάτων μυκήτων: ")
fungi = []

for i in range(int(b)):
    val = (input(f"Δείγμα {i+1}: "))
    fungi.append(val)
 
print(fungi)



headers = ["Βακτήριο", "Μύκητας", "Bio rep", "Tech rep", "Ζώνη αναστολής (mm)"]




filename = "αποτελέσματα.csv"
bio_rep = input("Αριθμός επαναλήψεων: ")
tech_rep = input("Αριθμός τεχνικών επαναλήψεων: ")

with open(filename, mode='w', newline='', encoding='utf-8-sig') as file:
    writer = csv.writer(file)
    
    
    writer.writerow(headers)

    for bacterias, fungis in product(bacteria, fungi):
        for i in range(1, int(bio_rep) + 1):
            for j in range(1, int(tech_rep) + 1):
                row = [bacterias, fungis, i, j, ""]
                writer.writerow(row)   





print ("\n###ΤΕΛΟΣ ΠΡΟΓΡΑΜΜΑΤΟΣ###")