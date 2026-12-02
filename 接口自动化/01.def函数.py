# 接口自动化 前置知识：看懂 python-autotest 项目需要补的四个语法
# 说明：这个文件不是新知识点，是把 python-autotest 项目里用到、但第二章还没学的语法单独拎出来
#      每个概念配最小示例，直接运行看输出即可
# 运行：在 PyCharm 里右键 Run，或命令行 python "01.def函数.py"


# ============================================================
# 一、def —— 函数：把一段代码装进盒子，起个名字
# ============================================================
# 你之前写的代码是从上往下一行行执行，执行完就没了
# 函数是"打包"：写一次，可以用很多次

print("========== 1. def 函数 ==========")

def greet(name):                 # def 定义函数，greet 是名字，name 是参数（外面传进来的东西）
    print("你好，" + name)        # 缩进的部分 = 函数体，只有被调用时才执行

# 注意：上面只是"定义"，还没执行。下面才是调用
greet("方楠")                    # 调用一次
greet("张三")                    # 再调用一次，同一段逻辑复用
print("↑ 上面两行输出，说明函数被调用了两次")


# --- 带返回值的函数：return ---
print()
print("--- return 返回值 ---")

def add(a, b):
    return a + b                 # return 把结果"交出去"，函数外能接住

result = add(3, 5)               # 接住返回值
print("add(3, 5) 的结果是：", result)

# 对比：print 和 return 的区别（面试常问）
def add_print(a, b):
    print(a + b)                 # 只打印，不交出去

def add_return(a, b):
    return a + b                 # 交出去

x = add_print(1, 2)              # 屏幕上会打印 3
print("add_print 的返回值是：", x)   # 但 x 是 None！因为它只打印没返回

y = add_return(1, 2)             # 屏幕上什么都不打印
print("add_return 的返回值是：", y)  # y 是 3


# ============================================================
# 二、class —— 类：把相关的函数装进一个"文件夹"
# ============================================================
# 为什么需要？python-autotest 里有 9 个用例，分成 查询/新增/删除 三组
# 用 class 分组，代码结构一眼就能看清

print()
print("========== 2. class 类 ==========")

class Calculator:                # class 定义类，Calculator 是类名（习惯首字母大写）

    def add(self, a, b):         # 类里的函数叫"方法"，第一个参数固定写 self
        return a + b

    def sub(self, a, b):
        return a - b

# 使用：先创建对象，再调用方法
calc = Calculator()              # 创建对象（实例化）
print("calc.add(10, 3) =", calc.add(10, 3))
print("calc.sub(10, 3) =", calc.sub(10, 3))

# self 是什么？—— 就是"这个对象自己"
# 调用 calc.add(10, 3) 时，Python 自动把 calc 传给 self，所以参数看起来少一个
# 你可以理解为：self 是"我这个对象的身份证"，方法内部要用自己的数据时靠它


# --- 类里的 __init__：对象一创建就自动执行 ---
print()
print("--- __init__ 初始化 ---")

class Student:

    def __init__(self, name, score):    # __init__ 在创建对象时自动调用
        self.name = name                # 把参数存到对象自己身上
        self.score = score

    def show(self):
        print(f"姓名：{self.name}，成绩：{self.score}")

s1 = Student("方楠", 85)                # 创建时自动执行 __init__，name 和 score 被存进去
s1.show()                               # 方法内部通过 self.name 取到刚才存的值


# ============================================================
# 三、yield —— "一分为二的 return"
# ============================================================
# python-autotest 的 session fixture 里用了 yield
# 它把函数劈成两半：yield 之前是"开场准备"，yield 之后是"散场清理"

print()
print("========== 3. yield ==========")

def demo_yield():
    print("  [1] 开场：准备资源（比如建立网络连接）")
    yield "资源"                 # 在这里把东西交出去，函数"暂停"
    print("  [2] 散场：清理资源（比如关闭连接）")

print("调用 demo_yield() 之前")
for item in demo_yield():        # 迭代时：先执行到 yield 拿到"资源"，再回来执行后半段
    print("  拿到：", item)
print("调用 demo_yield() 之后")

# 用更直白的方式对比 return 和 yield
print()
print("--- return vs yield ---")

def use_return():
    print("  执行第一句")
    return "结果"
    print("  这句永远不会执行")     # return 之后的代码是死代码

print("use_return 返回：", use_return())

def use_yield():
    print("  执行第一句")
    yield "结果"
    print("  yield 之后的代码会执行！")   # yield 后面的代码在下次迭代时执行

for v in use_yield():
    print("  收到：", v)


# ============================================================
# 四、装饰器 —— 在函数头上贴标签，不改函数本身就能加功能
# ============================================================
# 看到 @ 开头的就是装饰器
# python-autotest 里用了两个：@pytest.fixture 和 @pytest.mark.parametrize

print()
print("========== 4. 装饰器 ==========")

# --- 先理解"函数可以作为参数传递" ---
def say_hello():
    print("  你好")

def run_twice(func):             # 参数是一个函数
    func()                       # 调用它
    func()                       # 再调用一次

print("--- 函数可以当参数传 ---")
run_twice(say_hello)             # 把 say_hello 传进去，它被执行了两次


# --- 装饰器就是"用一个函数包住另一个函数" ---
print()
print("--- 手写一个最简单的装饰器 ---")

def my_decorator(func):                 # 接收一个函数
    def wrapper():                      # 定义一个新函数，把原函数包起来
        print("  【执行前】加个日志")
        func()                          # 原函数照常执行
        print("  【执行后】加个日志")
    return wrapper                      # 返回包好的新函数

@my_decorator                           # 这一行等于：do_something = my_decorator(do_something)
def do_something():
    print("  【原函数】我要做的事情")

do_something()                          # 调用时，实际上执行的是 wrapper

# 所以 @装饰器 的本质：
#   1. 把下面的函数整个作为参数，传给装饰器函数
#   2. 装饰器返回一个新函数，覆盖原来的名字
#   3. 之后调用原函数名，实际执行的是包了一层的新函数
# 好处：原函数一行都不用改，就多了额外功能


# --- 理解 parametrize 的原理：装饰器"让一个函数跑多遍" ---
print()
print("--- 模拟 @pytest.mark.parametrize 的效果 ---")

def 跑多遍(取值列表):
    def 装饰器(func):
        def wrapper():
            for 值 in 取值列表:          # 对列表里每个值，都执行一遍原函数
                func(值)
        return wrapper
    return 装饰器

@跑多遍([1, 2, 3, 50])                   # 传入一个列表
def 查文章(post_id):
    print(f"  正在查第 {post_id} 号文章")

查文章()                                  # 调用一次，但内部跑了 4 遍
# 这就是 pytest 里 test_get_multiple_ids 能输出 [1] [2] [3] [50] 四条的原因
# 区别只在于：pytest 把它显示成 4 个独立用例，失败了能定位到具体是哪个值


# ============================================================
# 五、小结：回到 python-autotest 项目
# ============================================================

print()
print("========== 5. 小结 ==========")
print("""
python-autotest 项目里这四个语法分别用在哪：

  def           → 每个 test_xxx 就是一个函数，pytest 自动挨个调用
  class         → TestGetPost / TestCreatePost / TestDeletePost 三个分组
  yield         → session fixture 里，yield 前建连接、yield 后关连接
  装饰器        → @pytest.fixture 声明"这是夹具"
                  @pytest.mark.parametrize 让一个函数跑多遍

还有两个小概念：
  assert        → 断言："我断定这里应该为真"，不为真就报错（测试失败）
  self          → 类方法里的"对象自己"，Python 自动传，不用手动传
""")
