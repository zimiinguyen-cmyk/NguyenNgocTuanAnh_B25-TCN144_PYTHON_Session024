class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000

# Nếu để thuộc tính points tự do (public), hậu quả đối với cơ sở dữ liệu và các phép toán cộng trừ điểm sau này là:
# Dữ liệu điểm bị rác
# Các phép tính điểm có thể bị lỗi
# Có thể làm crash chương trình

# Sau khi đổi thanh self.__points để kiểm tra dữ liệu trước khi cho phép gán giá trị mới, ta dùng @points.setter

# self là dư thừa vì hàm không sử dụng nó chỉ kiểm tra bill_amount >= 200000

# Ta cần dùng @staticmethod
# Khác nhau giữa @staticmethod và @classmethod:
# - @staticmethod
# + Không có cls
# + Không truy cập object hay class
# + Dùng cho hàm tiện ích
# - @classmethod
# + Có cls
# + Có thể truy cập class
# + Dùng để thao tác dữ liệu của class