# Python 学习笔记与练习代码

零基础转行 Python 的学习记录。按章节整理，每个 `.py` 文件对应一个知识点，注释里保留了当时的理解和踩坑记录。

## 目录结构

| 目录 | 内容 |
|---|---|
| `第一章/` | 入门与环境搭建 |
| `第二章/` | 字面量与变量、常见数据类型、输入输出、运算符、条件判断（if / match）、while 循环、for 循环、数据容器（list / str / tuple / set / dict） |
| `第三章/` | 网络与 HTTP 协议、JSON 数据结构、Apifox 接口调试、调用大模型 API（openai SDK + DeepSeek） |
| `接口自动化/` | 看懂接口自动化项目需要的前置语法（函数 / 类 / yield / 装饰器）；python-autotest 项目逐行讲解 |
| `练习/` | 课后练习与自测题（成绩单、教务管理系统、猜数字、购物车、通讯录） |

## 学习进度

| 阶段 | 内容 | 状态 |
|---|---|---|
| 第二章 | 变量、数据类型、运算符、条件判断、循环、五大数据容器 | 完成 |
| 第三章 | HTTP 协议、JSON、Apifox、调用大模型 API（P92–P99） | 完成 |
| 函数 | 函数基础与进阶（P57–P70） | 进行中 |
| 接口自动化 | 前置语法（函数 / 类 / yield / 装饰器）、项目逐行讲解 | 进行中 |
| 接口自动化 | pytest + requests，9 个用例全部通过（独立仓库） | 已完成初版 |

## 相关仓库

| 仓库 | 内容 |
|---|---|
| [python-learning-notes](https://github.com/FLHF-SERE/python-learning-notes) | 本仓库，学习笔记与练习 |
| [python-autotest](https://github.com/FLHF-SERE/python-autotest) | 接口自动化测试项目（pytest + requests） |

## 后续计划

- 函数基础与进阶（P57–P70）、模块与包（P71–P76）
- 面向对象基础 + 异常处理（P77–P87）
- OOP 高级：封装 / 继承 / 多态 / 抽象类（P160–P172）
- SQL 基础、Linux 常用命令
- 重写接口自动化项目：分层结构 + conftest + 参数化 + 断言分层

## 说明

- 代码为学习过程记录，部分文件保留了被注释掉的试错版本，用于对照理解
- 第二章及以前全部使用标准库；第三章起引入 openai SDK 调用大模型 API；接口自动化项目使用 pytest + requests
- 运行环境：Python 3.14 + PyCharm
- API 密钥统一从环境变量读取（`DEEPSEEK_API_KEY`），不写进代码、不提交到仓库

---

记录时间：2026-12
