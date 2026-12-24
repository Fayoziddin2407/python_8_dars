mahsulotlar={
    "klaviatura": 85000,
    "sichqoncha": 45000,
    "monitor": 1500000,
    "fleshka": 60000,
}

arzonlar=list(filter(lambda x: x[1]<100000, mahsulotlar.items()))

for nom, narx in arzonlar:
    print(nom, narx)

print("Umumiy narx:", sum(narx for nom, narx in arzonlar))