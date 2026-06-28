"""
多继承 一个子类可以继承多个父类
MRO原则(方法解析顺序): 当一个类继承了多个父类,默认使用第一个父类中的同名属性或方法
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

    def charge(self):
        print("正在充电...")

# 华为智驾
class HuaweiAiDriving:
    def __init__(self, version = "1.0.0"):
        self.version = version

    def run(self):
        print(f"正在使用华为智驾{self.version}进行自动驾驶...")

class AITO(Car, HuaweiAiDriving):

    def __init__(self, brand, model, color, owner, version="1.0.0"):
        super().__init__(brand, model, color, owner)
        HuaweiAiDriving.__init__(self, version)

    # 覆盖父类的方法
    def run(self):
        super().run()
        HuaweiAiDriving.run(self)

if __name__ == '__main__':
    car1 = AITO('AITO', 'M9', 'black', '张三', '1.1.0')
    print(AITO.__mro__) # 输出MRO(方法解析顺序)
    print(AITO.mro()) # 输出MRO(方法解析顺序)
    car1.start()
    car1.run()
    car1.stop()
    car1.charge()
