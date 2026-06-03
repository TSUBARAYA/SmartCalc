"""
SmartCalc 智能科学计算器
支持四则运算、括号、幂运算，自动保存运算历史到本地日志
"""
import os
from datetime import datetime

LOG_FILE = "calc_history.log"

class SmartCalculator:
    def __init__(self):
        self.history = []
        self.load_history()

    def load_history(self):
        if os.path.exists(LOG_FILE):
            with open(LOG_FILE, "r", encoding="utf-8") as f:
                self.history = f.readlines()

    def save_record(self, expr, res):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        record = f"[{now}] {expr} = {res}\n"
        self.history.append(record)
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(record)

    def calculate(self, expression: str):
        try:
            allow_chars = "0123456789+-*/(). "
            for char in expression:
                if char not in allow_chars:
                    return "非法字符，仅支持数字 +-*/() "
            calc_str = expression.replace("^", "**")
            result = eval(calc_str)
            self.save_record(expression, result)
            return result
        except ZeroDivisionError:
            return "错误：除数不能为0"
        except SyntaxError:
            return "错误：表达式格式错误"
        except Exception as e:
            return f"运算异常：{str(e)}"

    def show_history(self):
        if not self.history:
            print("暂无运算记录")
            return
        print("=====运算历史记录=====")
        for item in self.history[-20:]:
            print(item.strip())


def run_console():
    calc = SmartCalculator()
    print("====智能科学计算器 V1.0====")
    print("指令：h=查看历史 | q=退出程序 | 支持^幂运算")
    while True:
        user_input = input("\n请输入算式：").strip()
        if user_input.lower() == "q":
            print("程序退出，记录已自动保存！")
            break
        if user_input.lower() == "h":
            calc.show_history()
            continue
        if not user_input:
            continue
        ans = calc.calculate(user_input)
        print(f"结果：{ans}")


if __name__ == "__main__":
    run_console()