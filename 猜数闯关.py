import random

number = random.randint(1, 100)
counter = 0
low = 1
high = 100

while counter < 5:
    try:
        user = int(input("请输入数字："))
    except ValueError:
        print("输入错误，请输入整数！")
        continue

    if user < low or user > high:
        print("超出范围，请重新输入！")
        continue

    counter += 1
    if user == number:
        print(f"恭喜第{counter}次猜对！")
        break
    elif user > number:
        high = user - 1
        num1 = 5 - counter
        if counter < 5:
            print(f"猜大了，剩余{num1}次，请继续！\n")
        else:
            print(f"猜大了，次数已用完，正确答案是{number}，游戏结束")
            break
    elif user < number:
        low = user + 1
        num2 = 5 - counter
        if counter < 5:
            print(f"猜小了，剩余{num2}次，请继续！\n")
        else:
            print(f"猜小了，次数已用完，正确答案是{number}，游戏结束")
            break

    print(f"当前可猜范围：{low} ~ {high}")