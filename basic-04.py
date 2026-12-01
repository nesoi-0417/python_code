str1 = 'Hello World!'
print(str1)        # 輸出完整字符串
print(str1[0])     # 輸出字符串中的第一個字符
print(str1[2:7])   # 輸出字符串中第三個至第五個之間的字符串
print(str1[2:])    # 輸出從第三個字符開始的字符串
print(str1 * 2)    # 輸出字符串兩次
print(f"Length of string = {len(str1)}") 

# 走訪
for letter in str1: 
    print(f"curent letter: {letter}")