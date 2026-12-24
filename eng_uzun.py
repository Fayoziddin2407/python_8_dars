from functools import reduce

sozlar=["olma", "tarvuz", "nok"]
eng_uzun=reduce(lambda a, b: a if len(a)>=len(b) else b, sozlar)
print(eng_uzun)