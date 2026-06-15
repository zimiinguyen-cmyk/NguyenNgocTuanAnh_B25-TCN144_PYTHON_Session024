
class CoffeeOrder:
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    @property
    def total_amount(self):
        return self.__total_amount

    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.vat_rate)

    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate
# Việc gán trực tiếp order_table1.total_amount = 0 từ bên ngoài đang vi phạm tính chất cốt lõi đang vi phạm tính chất Đóng gói của OOP
# Để ngăn chặn việc truy cập và gán giá trị tự do từ bên ngoài, ta cần đổi tên thuộc tính total_amount thành __total_amount gì để kích hoạt cơ chế Name Mangling trong Python
# Sau khi đã che giấu thuộc tính total_amount, nếu muốn các phần khác của chương trình vẫn có thể xem được tổng tiền (chỉ đọc, không được sửa), ta cần dùng Decorator @property
# Tại dòng lệnh self.vat_rate = new_rate trong hàm update_vat_rate, Python thực chất đang làm hành động: self.vat_rate = new_rate không cập nhật Class Attribute vat_rate, mà tạo một Instance Attribute vat_rate riêng
# Để thay đổi VAT cho toàn bộ hệ thống, phải dùng @classmethod và thay self thanh cls