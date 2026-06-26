import random

def generate_phone_number():
    # 前两位
    first_digit = '1'
    second_digit = random.choice([3, 4, 5, 7, 8])
    # 第三位
    third_digit = random.randint(0, 9)
    # 后八位
    suffix = ''
    for i in range(8):
        suffix += str(random.randint(0, 9))
    return f'{first_digit}{second_digit}{third_digit}{suffix}'

# 生成10个随机手机号
for _ in range(40):
    print(generate_phone_number())
