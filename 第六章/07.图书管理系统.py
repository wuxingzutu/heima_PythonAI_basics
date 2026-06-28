from abc import ABC, abstractmethod
import json


# 书籍类
class Book:
    # 构造方法
    def __init__(self, id, name, author, total_num):
        self.id = id  # 书籍编号
        self.name = name  # 书籍名称
        self.author = author  # 作者
        self.total_num = total_num  # 总数
        self.__available_num = total_num  # 可用数(私有属性)

    # 借书
    def borrow(self):
        if self.__available_num > 0:
            self.__available_num -= 1
            return True
        else:
            return False

    # 还书
    def return_book(self):
        self.__available_num += 1

    # 获取可用数
    def get_available_num(self):
        return self.__available_num


# 抽象类: 只能被继承,不能被实例化.规定子类必须实现哪些方法,强制子类遵守统一代码规范
# Python中的抽象类, 需要继承abc模块中的ABC类 -> Abstract Base Class
# 会员类(抽象类)
class Member(ABC):
    # 构造方法
    def __init__(self, card_id, name, password):
        self.card_id = card_id  # 会员卡编号
        self.name = name  # 姓名
        self.__password = password  # 密码
        self.__borrowed_books = []  # 借阅的图书列表(私有属性)

    # 借书
    def borrow_book(self, book: Book):
        # 判断当前会员借阅数量是否达到最大限制
        if len(self.__borrowed_books) >= self.get_max_books():
            print("当前会员借阅数量已达到最大限制")
            return False

        # 借阅图书
        if book.borrow():
            self.__borrowed_books.append(book)
            print(f"{self.name}成功借阅{book.name}")
            return True
        else:
            print(f"{book.name}无库存,借阅失败")
            return False

    # 还书
    def return_book(self, book: Book):
        # 判断当前会员是否借阅过该书
        if book in self.__borrowed_books:
            book.return_book()
            self.__borrowed_books.remove(book)
            print(f"{self.name}成功还回{book.name}")
        else:
            print(f"{self.name}未借阅过{book.name}")

    def get_password(self):
        return self.__password

    def get_borrowed_books(self):
        return self.__borrowed_books

    # 获取最大借阅数量 抽象方法必须在子类中实现
    @abstractmethod  # 装饰器 抽象方法
    def get_max_books(self) -> int:
        pass


# 普通会员类
class NormalMember(Member):
    pass

    def get_max_books(self) -> int:
        return 3


# vip会员类
class VipMember(Member):
    # 新增vip等级属性
    def __init__(self, card_id, name, password, vip_level):
        super().__init__(card_id, name, password)
        self.vip_level = vip_level

    def get_max_books(self) -> int:
        return 6 + self.vip_level


# 图书管理系统类
class LibrarySystem:
    # 构造方法
    def __init__(self):
        self.books = {}  # 图书列表 键:图书编号 值:图书对象
        self.members = {}  # 会员列表 键:会员卡编号 值:会员对象
        self.current_member: Member | None = None  # 当前登录会员
        # 加载数据
        self.load_books_data()
        self.load_members_data()

    # 加载书籍数据
    def load_books_data(self):
        # 加载 data/books.json 文件
        with open("data/books.json", "r", encoding="utf-8") as f:
            books = json.load(f)
            for book in books:
                self.books[book["编号"]] = Book(book["编号"], book["标题"], book["作者"], book["数量"])
            print("加载书籍数据成功")

    # 加载会员数据
    def load_members_data(self):
        # 加载 data/members.json 文件
        with open("data/members.json", "r", encoding="utf-8") as f:
            members = json.load(f)
            for member in members:
                if member["卡号"].startswith("V"):
                    self.members[member["卡号"]] = VipMember(member["卡号"], member["姓名"], member["密码"],
                                                             member["会员等级"])
                else:
                    self.members[member["卡号"]] = NormalMember(member["卡号"], member["姓名"], member["密码"])
            print("加载会员数据成功")

    # 登录
    def login(self):
        while True:
            print("[登录]")
            member_id = input("请输入会员卡号")

            # 判断卡号是否存在
            if member_id not in self.members:
                print("会员卡号不存在")
                continue

            password = input("请输入密码")
            # 判断密码是否正确
            member = self.members[member_id]
            if member.get_password() != password:
                print("密码错误")
                continue
            self.current_member = member
            print(f"{member.name}登录成功")
            return True

    # 借阅图书
    def borrow_book(self):
        # 1.展示当前图书列表
        print("[图书列表]")
        for book in self.books.values():
            print(
                f"编号:{book.id} 标题:{book.name} 作者:{book.author} 总数:{book.total_num} 可用数:{book.get_available_num()}")
        # 2.输入图书编号,进行借书
        book_id = input("请输入借阅图书编号")
        if book_id not in self.books:
            print("图书编号不存在")
            return
        book = self.books[book_id]
        self.current_member.borrow_book(book)

    # 归还图书
    def return_book(self):
        # 1.展示已借阅图书列表
        print("[已借阅图书列表]")
        for book in self.current_member.get_borrowed_books():
            print(f"编号:{book.id} 标题:{book.name} 作者:{book.author}")
        # 2.输入图书编号,进行还书
        book_id = input("请输入归还图书编号")
        if book_id not in self.books:
            print("该图书编号不存在")
            return
        book = self.books[book_id]
        self.current_member.return_book(book)

    # 查看已借阅图书列表
    def borrowed_books_list(self):
        print("[已借阅图书列表]")
        borrowed_books = self.current_member.get_borrowed_books()
        if not borrowed_books:
            print("您没有借阅图书")
        else:
            i = 1 # 索引
            for book in borrowed_books:
                print(f"{i}.编号:{book.id} 标题:{book.name} 作者:{book.author}")
                i += 1

    # 运行
    def run(self):
        if self.login():
            while True:
                print()
                print("[图书管理系统]")
                print("1.借阅图书")
                print("2.归还图书")
                print("3.查看借阅")
                print("4.退出系统")
                choice = input("请选择操作")
                match choice:
                    case "1":
                        self.borrow_book()
                    case "2":
                        self.return_book()
                    case "3":
                        self.borrowed_books_list()
                    case "4":
                        print("退出系统")
                        return
                    case _:
                        print("无效输入")


if __name__ == '__main__':
    library_system = LibrarySystem()
    print()
    library_system.run()
