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
menu = """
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

    print(menu)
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
                    print(f"商品名称：{goods_name}，商品价格：{goods_info['价格']}，商品数量：{goods_info['数量']},已查询")

        case "5": # 退出购物车
            print("欢迎下次使用")
            break
        case _: # 默认
            print("输入错误，请重新输入")

