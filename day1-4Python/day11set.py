# name={"Nila","Kala","Mani","Mani","Jeya"}
# print(type(name))
# print(name)
# len(name)

# # name={"v"}
# # print(name)
# name.add("karthi")
# print(name)
# # name.add("Mani")
# # print(name)
# name.update(["KAni","jeya","Keerthi"])
# print(name)
# name.remove("jeya")
# print(name)
# name.discard("KAni")
# print(name)
# # name.clear()
# # print(name)
# del name
# print(name)

# empty_set=set()
# print(empty_set)
# name="Apple"
# empty_set.update(name)
# print(empty_set)
# char={"book"}
# print(char)
# char.add("pens")
# print(char)
# char.update(["banana","Apple","grapes"])
# print(char)

# set1={1,2,3,4,5}
# set2={4,5,6,7}

# union=set1.union(set2)
# print("union")
# print(union)

# intersection=set1.intersection(set2)
# print("intersection")
# print(intersection)

# symmetric=set1.symmetric_difference(set2)
# print("Symmetric")
# print(symmetric)
# different=set1.difference(set2)
# print("different1")
# print(different)

# different2=set2.difference(set1)
# print("Different2")
# print(different2)

# orginal_set={"orange","grapes","banana"}
# print("orginal_set:",orginal_set)

# copy_set=orginal_set.copy()
# print("copy_set  :",copy_set)

# copy_set.add("MAngo")
# print("copy_set  :",copy_set)
# a={1,2}
# b={1,2,3}
# print(a.issubset(b))


# Day 10 Dictionary

stdu={"name":"ABC",
      "Age":20,
      "Course":"python"}
print(stdu)

stdu["city"]="chennai"
print(stdu)

stdu["Age"]=30
print(stdu)

stdu.update({"Age":50,"grade":"A"})
print(stdu)