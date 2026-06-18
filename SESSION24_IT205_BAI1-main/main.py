# Hệ thống quản lý hóa đơn Rikkei Coffee
class CoffeeOrder:
    # Thuộc tính của lớp (Class Attribute)
    __vat_rate = 0.10  # Mặc định thuế VAT là 10%

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0  # Lỗ hổng 1: Thuộc tính public dễ bị sửa đổi

    # -------------------------------------------------------------------------
    # GETTER / PROPERTY (TÍNH ĐÓNG GÓI)
    # -------------------------------------------------------------------------

    @property
    def total_amount(self) -> float:
        """Cung cấp quyền truy cập 'Chỉ đọc' vào tổng tiền hóa đơn từ bên ngoài."""
        return self.__total_amount

    @property
    def vat_rate(self) -> float:
        """Cho phép thực thể bên ngoài xem mức thuế VAT hiện tại của hệ thống."""
        return CoffeeOrder.__vat_rate

    # Phương thức thêm tiền món ăn vào hóa đơn

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    # Tính tổng tiền khách phải trả (đã cộng VAT)
    def calculate_final_bill(self):
        return self.__total_amount * (1 + CoffeeOrder.__vat_rate)

    # Lỗ hổng 2: Dùng Instance Method để thay đổi Class Attribute
    @classmethod
    def update_vat_rate(cls, new_rate):
        """Cập nhật thuế VAT hệ thống một lần duy nhất cho toàn bộ các hóa đơn.

        Sử dụng tham số cls để tác động trực tiếp vào thuộc tính của Class.
        """
        if not (0 <= new_rate <= 1):
            print(
                "[Lỗi]: Mức thuế VAT mới phải nằm trong khoảng từ 0 đến 1 (0% - 100%)!")
            return
        cls.__vat_rate = new_rate


# --- KỊCH BẢN TẤN CÔNG & LỖI HỆ THỐNG ---
# Khách vào quán, hệ thống mở hóa đơn cho 2 bàn
order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Khách gọi món
order_table1.add_item(50000)  # Bàn 1 gọi Cà phê sữa
order_table2.add_item(30000)  # Bàn 2 gọi Trà đào

# 1. Nhân viên gian lận tự gán đè tổng tiền của Bàn 1 về 0 để ăn trộm tiền
# order_table1.total_amount = 0

order_table1.total_amount


# 2. Quản lý chi nhánh cập nhật thuế VAT xuống 8% (0.08) cho hệ thống
CoffeeOrder.update_vat_rate(0.08)

print(f"Tổng tiền Bàn 1 (sau VAT): {order_table1.calculate_final_bill()} VNĐ")
print(f"Thuế VAT đang áp dụng cho Bàn 1: {order_table1.vat_rate}")
print(f"Thuế VAT đang áp dụng cho Bàn 2: {order_table2.vat_rate}")


# Việc gán trực tiếp order_table1.total_amount = 0 từ bên ngoài đang vi phạm nghiêm trọng Tính đóng gói (Encapsulation). Tính chất này yêu cầu trạng thái nội bộ của đối tượng phải được che giấu và chỉ được thay đổi thông qua các phương thức kiểm soát công khai (Public Methods).
# Để kích hoạt cơ chế Name Mangling nhằm che giấu thuộc tính, ta cần đổi tên thuộc tính total_amount bằng cách thêm hai dấu gạch dưới vào phía trước: __total_amount. Lúc này Python sẽ âm thầm đổi tên biến thành _CoffeeOrder__total_amount khiến bên ngoài không thể truy cập trực tiếp bằng tên cũ được nữa.
# ta cần dùng decorator @property
# rong Python, khi ta dùng self.vat_rate = new_rate bên trong một Instance Method, Python sẽ không sửa biến của Class. Thay vào đó, nó tự động tạo ra một biến Instance mới trùng tên nằm riêng trong đối tượng order_table1 và gán đè giá trị mới vào đó. Điều này làm biến Class vat_rate gốc bị che mờ tại đối tượng đó, trong khi các đối tượng khác (như order_table2) vẫn tham chiếu đến biến Class gốc (10%), gây ra hiện tượng mất đồng bộ.
# Để thay đổi biến Class cho toàn bộ hệ thống, ta phải chuyển hàm đó thành một phương thức lớp bằng Decorator @classmethod, đồng thời thay tham số đại diện self (đối tượng) bằng tham số cls (đại diện cho chính Class).