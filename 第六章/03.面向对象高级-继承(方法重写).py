"""
重写父类方法

"""

class Car: # 默认继承Object类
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

    # 补充能源
    def charge(self):
        print("正在补充能源...")

# 油车 子类
class FuelCar(Car):
    # 重写父类方法
    def charge(self):
        Car.charge(self) # ①调用父类方法
        print("正在补充燃油...")

# 电车 子类
class ElectricCar(Car):
    # 重写父类方法
    def charge(self):
        super().charge() # ②调用父类方法（推荐）
        print("正在充电...")

if __name__ == '__main__':
    car1 = FuelCar('BMW', 'X5', 'red', '张三')
    car2 = ElectricCar('Tesla', 'ModelY', 'black', '李四')
    car1.charge()
    car2.charge()

