#                          1 - misol
# a = lambda x : x * 2
# listt = [2, 4, 5, 6]
# q = map(a, listt)
# print(list(q))

#                          2 - misol

# a = lambda x : x **2
# list1 = [2, 3, 4, 5, 6, 7]

# q = map(a, list1)
# print(list(q))

#                           3 - misol

# lsit = [2, 4, 5, 6, 7]
# x = lambda x : x + 10
# q = map(x, lsit)
# print(list(q))

#                            4 - misol

# lsit = [2, 34, 5, 6, 7, 8]
# strs = lambda x: str(x)
# q = map(strs, lsit)
# print(list(q))

#                            5 - misol

# ism = ["ali", "vali"]
#
# x = lambda x : x.upper()
# q = map(x, ism)
# print(list(q))

#                            6 - misol

# listt = [6, 7, 8, 9, 0, 6]
#
# q = lambda x : x % 2 == 0
# s = filter(q, listt)
# print(list(s))

#                             7 - misol

# listt = [4, 5, 6, -7, -2  , 4]
#
# q = lambda x : x > 0
# s = filter(q, listt)
# print(list(s))

#                              8 - misol

# listt = [3 , 5, 6 ,45, 443, 2323, 542, 34, 232, 34, 54]
# q = lambda x : x > 50
# s = filter(q , listt)
# print(list(s))

#                               9 - misol

# listt = ['wdfwfrw' , 'qf']
#
# q = lambda x: len(x) > 5
# a = filter(q, listt)
# print(list(a))

#                               10 - misol

# lisrt = [ 3, 4, 5, 6, 7, 34, 23, 23, 23, 43, 234, 45]
# q = lambda x : x % 3 == 0
# a = filter(q, lisrt)
# print(list(a))

#                               11 - misol

# x = [4 , 5, 6 ,7 , 5 ,6]
#
# q = lambda x: x**3
# d = map(q,x)
# print(list(d))

#                               12 - misol

# x = [3 , 45, 6, 7, 88 , 90]
# result = list(map(lambda i: i % 10, x))
# print(list(result))

#                               13 - misol

# lisr = ['asdas' , 'adfrf' , 'arfrfrfwfew']
# resu = lambda x : len(x)
# lt = map(resu , lisr)
# print(list(lt))

#                                14 - misol

# listt = [3 , 5, 6, 7, 8, 9 ,0]
# da = lambda x : "musbat" if x > 0 else "manfiy" if x < 0 else "nol"
# sdt = map(da, listt)
# print(list(sdt))

#                                 15 - misol

# text = 'dojfoan fajnjdn  sjvbbajbvb iaosvaov'.split()
#
# x = lambda x : x.capitalize()
# q = map(x , text)
# print(list(q))

#                                 23 - misol

# words = ["salom", "dunyo", "python", "juda", "zo'r"]
#
# result = " ".join(words)
#
# print(result)

#                                 24 - misol

# from functools import reduce
#
# numbers = [5, 12, 3, 99, 45]
#
# s = lambda a, b: a if a > b else b
#
# result = reduce(s, numbers)
#
# print(result)

#                                 25 - misol
#
# names = ["Ali", "Vali", "Sardor"]
# scores = [80, 90, 70]
#
# result = list(zip(names, scores))
#
# print(result)

#                                 26 - misol

# months = ["Yanvar", "Fevral", "Mart"]
# numbers = [1, 2, 3]
#
# result = list(zip(months, numbers))
#
# print(result)

#                                 27 - misol

# names = ["Ali", "Vali"]
# ages = [20, 21]
# groups = ["A1", "B1"]
#
# result = list(zip(names, ages, groups))
#
# print(result)

#                              28 - misol

# products = ["Olma", "Banan", "Uzum"]
# prices = [5000, 8000, 12000]
#
# result = list(zip(products, prices))
#
# print(result)



























































































































