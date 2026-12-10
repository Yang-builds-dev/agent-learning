# print(100)

# x = 200
# print(x)
# print(type(x))

# x = "hello python"
# print(x)
# print(type(x))

# X = True
# print(X)
# print(type(x))

# # C: int x = 10;  Python:
# x = 10            # 无需声明类型
# x = "hello"       # 合法！类型可以随时变（动态类型）
# print(type(x))    # 随时查看类型：type() 是新朋友

# # f-string：C 的 sprintf 完美替代
# name = "杨工"
# years = 1
# print(f"{name}有{years}年C++经验，正在转型AI")  # 注意引号前的 f

# # 数字：int 永不溢出！
# big = 2 ** 2    # 2的100次方，C 里早就炸了
# print(big)

# # 布尔与空值：注意首字母大写，这是 C 出身最容易翻车的地方
# flag = True       # 不是 true
# nothing = None    # ≈ NULL

a = 1
b = 2
c = 3

temp = a

a = b
b = c
c = temp
print(a, b, c)

print(type(False))
print(type(False - 1))

print(isinstance(a, int))
