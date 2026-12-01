import math

name = "王大明"
score = 80
print(type(name))
print(type(score))

print("1" + ".." * 10)
print(name + "的成績為" + str(score))

# ,
print(name, score)
print("test1")
print(name, score, sep = " & ", end = " ")
print("test2")
print(name, score, sep = " & ", end = "\n")
print("test3")

# 參數格式化: %
# %s ==> str
# %d ==> int
# %f ==> float
# %c ==> char
print("2" + ".." * 10)
print("%s的成績為%d"%(name, score))
print("PI = %f"%(math.pi))
print("PI = %10.3f"%(math.pi)) # 總長度10，小數為3，「.」也算長度
print("PI = %6.0f"%(math.pi))
print("PI = %.3f"%(math.pi))

# 參數格式化: format
print("3" + ".." * 10)
print("{}的成績為{}".format(name, score))
print("PI = {}".format(math.pi))
print("PI = {:10.3f}".format(math.pi))
print("PI = {:6.0f}".format(math.pi))
print("PI = {:.3f}".format(math.pi))


# f-string  python3.6以後
print("4" + ".." * 10)
print(f"{name}的成績為{score}")
print(f"PI = {math.pi}")
print(f"PI = {math.pi:10.3f}")
print(f"PI = {math.pi:6.0f}")
print(f"PI = {math.pi:.3f}")

