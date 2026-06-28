"""
鸭子类型: 只关注对象的行为,不关注类型,无需继承.

"""

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def swimming(self):
        print("Dog正在游泳")

class Duck:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def swimming(self):
        print("Duck正在游泳")

class Pig:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def swimming(self):
        print("Pig正在游泳")

def go_swimming(animal): # 可以匹配多个类型,多态
    animal.swimming()

if __name__ == '__main__':
    go_swimming(Dog("旺财", 5))
    go_swimming(Duck("小黄鸭", 2))
    go_swimming(Pig("小猪", 3))