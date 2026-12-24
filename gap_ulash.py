from functools import reduce

sozlar=["Men", "Python", "o'rganyapman"]
gap=reduce(lambda a,b: a+" "+b, sozlar)
print(gap)