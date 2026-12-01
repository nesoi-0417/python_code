# 宣告 list
print("..........1.........")
list_data = ['abcd', 786, 2.23, 'John', 70.2, 786, 786]
print(list_data)
tinyList = [123, 'Joe']
print(tinyList)
     
print(list_data[0])    
print(list_data[1:3])   
print(list_data[2:])    
print(list_data * 2)
print(list_data + tinyList)

# update
print("..........2.........")
print(list_data)
list_data[2] = "aaaa"
print(list_data)

# delete
print("..........3.........")
print(list_data)
del list_data[1]
print(list_data)

# insert
print("..........4.........")
print(list_data)
list_data.insert(2, "eeee")
print(list_data)

# 走訪
print("..........5.........")
print(list_data[2])
for e in list_data:
    print(e)

print("..........6.........")
print(len(list_data))

print("..........7.........")
print(f"cout for 786: {list_data.count(786)}")
