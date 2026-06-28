"""
封装: 将数据(属性)和方法(函数)绑定在一起,形成一个独立的单元(类),
保护数据不被外部访问,只能在内部访问。通过访问修饰符实现封装
    1.私有属性:在属性名前加__
    2.私有方法:在方法名前加__
Python中没有真正的私有机制，只是约定
"""


class Car:
    def __init__(self, brand, model, color, owner):
        self.brand = brand  # 品牌
        self.model = model  # 型号
        self.color = color  # 颜色
        self.__owner =  owner # 所有者(私有属性)

    def start(self):
        print(f"{self.__owner}的{self.brand} {self.model}启动...")

    def run(self):
        print(f"{self.brand} {self.model}正在行驶...")
        self.__control_fuel() # 内部调用私有方法

    def stop(self):
        print(f"{self.brand} {self.model}停止...")

    def __control_fuel(self): # 私有方法
        print("正在控制油门...")

    # 通过方法访问私有属性
    def get_owner(self): # 获取所有者
        return self.__owner[0:1] + '*'


if __name__ == "__main__":
    car = Car("Audi", "A8", "黑色", "张三")
    print(car.brand)
    print(car.model)
    print(car.color)
    print(car.get_owner())
    # print(car.__owner) # 无法访问
    # print(car._Car__owner) # 正常访问
    car.start()
    car.run()
    car.stop()
    # car.__control_fuel() # 无法访问
    # car._Car__control_fuel() # 正常访问