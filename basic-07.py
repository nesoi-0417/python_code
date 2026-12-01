# 建立
print("..........1.........")
dict1 = {"name": "John", 'code': 5734, 'dept': 'sales'}
print(dict1)

# 再新增
print("..........2.........")
dict1['one'] = "this is one"
print(dict1)

dict2 = {}
dict2['one'] = 'one'
dict2[2] = 'two'
print(dict2)

# 取值
print("..........3.........")
print(dict1['code'])
print(dict2['one'])
# print(dict1['sample'])            #不存在，error
print(dict1.get('sample'))          #不存在，預設為None
print(dict1.get('sample', 'No'))    #不存在，指定為No

# 修改
print("..........4.........")
print(dict1)
dict1['name'] = 'Bill'
print(dict1)

# 刪除
print("..........5.........")
print(dict1)
del dict1['name']
print(dict1)

# 走訪

# 取key，藉由key產生value
print("..........6.........")
for key in dict1:
    print(f"{key}: {dict1[key]}")

# 使用items()
print("..........7.........")
for item in dict1.items():
    print(item)

# 使用items()
print("..........8.........")
for key, value in dict1.items():
    print(f"{key}: {value}")