def bolish(a, b):
    if b==0:
        return "0 ga bo'lib bo'lmaydi"
    return a/b

amallar={
    "+": lambda a,b: a+b,
    "-": lambda a,b: a-b,
    "*": lambda a,b: a*b,
    "/": bolish,
    "**": lambda a,b: a**b,
}

def hisobla(a, amal, b):
    if amal not in amallar:
        return "Noma'lum amal"
    return amallar[amal](a, b)

print(hisobla(10, "/", 4))
print(hisobla(5, "/", 0))
print(hisobla(2, "**", 5))