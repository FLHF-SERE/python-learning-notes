# 字典定义---使用键值(key:value)来存储数据，每一个键对应一个值，通过键（key）可以获取对应的值（value）
# 特点：键值对(key:value)存储，键key不可重复（如果重复，后面的值会覆盖前面的值），值value可重复的，可修改的
# key是不可变类型、不可以修改，比如字符串、数字、元组

# dict1 = {"name": "张三", "age": 18, "sex": "man"}
# print(dict1)
# print(type(dict1))
#
#
# # 访问字典中的数据
# print(dict1["name"])  # 输出: 张三
# dict1["name"] = "李四"  # 修改字典中的数据
# print(dict1)  # 输出

# dict1 = {"张三" : 657, "李四" : 701, "王五" : 633}
# # 常用操作
# # 添加
# # 字典名称["key"] = "value"
# dict1["赵六"] = 689
# print(dict1)
#
# # 删除
# # 字典名称.pop("key")---删除指定key及对应的value，返回该key对应的value
# dict1.pop("张三")
# print(dict1)
# # del 字典名称["key"] = value---删除指定key及对应的value
# del dict1["李四"]
# print(dict1)
#
# # 修改
# # 字典名称["key"] = "new_value"
# dict1["王五"] = 666
# print(dict1)
#
# # 查询
# # 字典名称["key"]---根据key获取对应的value
# print(dict1["王五"])
# # 字典名称.get["key"]---根据key获取对应的value，如果key不存在，返回None，不会报错
# print(dict1.get("王五"))
# # 字典名称.keys()---获取所有key
# print(dict1.keys())
# # 字典名称.values()---获取所有value
# print(dict1.values())
# # 字典名称.items()---获取所有key-value键值对
# print(dict1.items())
#
#
# # 遍历
# for k in dict1.keys():
#     print(k, dict1[k])
#
# for item in dict1.items():
#     print(item[0], item[1])
#
# for k,v in dict1.items():
#     print(k, v)



# 案例
"""
开发一个购物车管理系统，实现商品信息的添加、修改、删除、查询功能。系统使用自定义对象存储商品数据，通过控制台菜单与用户交互。
具体功能如下：
    1. 添加购物车：用户根据提示录入商品名称、以及该商品的价格、数量，保存该商品信息到购物车。
    2. 修改购物车：要求用户输入要修改的购物车商品名称，然后再提示输入该商品的价格、数量，输入完成后修改该商品信息。
    3. 删除购物车：要求用户输入要删除的购物车名称，根据名称删除购物车中的商品。
    4. 查询购物车：将购物车中的商品信息展示出来，格式为："商品名称: xxx, 商品价格: xxx, 商品数量: xxx"。
    5. 退出购物车
"""
# 结构：shopping_cart = {"商品名称" : {"价格": , "数量": }，"商品名称" : {"价格": , "数量": }}
shopping_cart = {}

# 1. 制作菜单
print("欢迎使用购物车管理系统")
meun = """
#########购物车系统##########
#       1. 添加购物车       #
#       2. 修改购物车       #
#       3. 删除购物车       #
#       4. 查询购物车       #
#       5. 退出购物车       #
###########################
"""
print("欢迎使用购物车管理系统")

while True:

    print(meun)
    choice = input("请输入你的选择(1-5): ")
    match choice:
        case "1": # 添加购物车
            goods_name = input("请输入商品名称: ")
            goods_price = float(input("请输入商品价格: "))
            goods_quantity = int(input("请输入商品数量: "))
            # 判断商品名称是否已存在
            if goods_name in shopping_cart:
                print("商品已存在，请勿重复添加")
            else:
                shopping_cart[goods_name] = {"价格": goods_price, "数量": goods_quantity}
                print(f"商品名称：{goods_name}，商品价格：{goods_price}，商品数量：{goods_quantity}，已添加到购物车")
        case "2": # 修改购物车
            goods_name = input("请输入要修改的商品名称: ")

            # 判断商品名称是否已存在
            if goods_name not in shopping_cart:
                print("商品不存在，请勿修改不存在的商品")
            else:
                goods_price = float(input("请输入新的商品价格: "))
                goods_quantity = int(input("请输入新的商品数量: "))
                shopping_cart[goods_name] = {"价格": goods_price, "数量": goods_quantity}
                print(f"商品名称：{goods_name}，商品价格：{goods_price}，商品数量：{goods_quantity}，已修改")
        case "3": # 删除购物车
            goods_name = input("请输入要删除的商品名称: ")
            if goods_name not in shopping_cart:
                print("商品不存在，请勿删除不存在的商品")
            else:
                shopping_cart.pop(goods_name) # del shopping_cart[goods_name]
                print(f"商品名称：{goods_name}，已删除")
        case "4":
            if not shopping_cart:
                print("购物车为空，请先添加商品")
            else:
                for goods_name, goods_info in shopping_cart.items():
                    print(f"商品名称：{goods_name}，商品价格：{goods_info['价格']}，商品数量：{goods_info['数量']}")

        case "5": # 退出购物车
            print("欢迎下次使用")
            break
        case _: # 默认
            print("输入错误，请重新输入")












