# 随机猜数字
# import random
# random_number = random.randint(1, 100)
# count = 0
# player_guess = 0
#
# while player_guess != random_number and count < 5:
#     player_guess = int(input("猜数字："))
#     count += 1
#     if player_guess < random_number:
#         print("小了")
#     elif player_guess > random_number:
#         print("大了")
#
# print(f"猜对了，共猜了{count}次")

#第二版猜数字
import random
random_number = random.randint(1, 100)
count = 0

while count < 5:
    player_guess = int(input("猜数字："))
    count += 1
    if player_guess == random_number:
        print(f"猜对了，一共猜了{count}次")
        break
    elif player_guess > random_number:
        print("大了")
    else:
        print("小了")

else:
    print(f"机会用完了，一共猜了{count}次，正确答案是{random_number}")









