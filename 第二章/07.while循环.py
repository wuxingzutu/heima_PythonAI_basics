# while循环 : 打印10遍“人生苦短我用python”
# while循环用在循环次数未知或只知道循环开始/结束条件的循环

# i = 0
# while i < 10:
#     print("人生苦短我用python")
#     i += 1
# else: # while循环的else块，循环正常结束后执行,break后不执行.
#     print("循环结束")

# 计算1-100之间所有偶数的和
sum = 0
i = 1
while i <= 100:
    if i % 2 == 0:
        sum += i
    i += 1
print(sum)
