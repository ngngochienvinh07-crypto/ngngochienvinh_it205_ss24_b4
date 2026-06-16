"""
Phân tích Thiết kế Lớp (Class Design Document)
Class: MenuItem
1. Class Attributes (Thuộc tính lớp)
service_charge = 0.0
Lưu phụ phí dịch vụ áp dụng chung cho toàn bộ menu.
Được chia sẻ bởi tất cả các đối tượng MenuItem.
Thay đổi thông qua @classmethod.
2. Instance Attributes (Thuộc tính đối tượng)
Public Attributes
item_id
Mã món.
Ví dụ: CF01, TE01.
item_name
Tên món.
Ví dụ: Cà Phê Đen.
Private Attributes (Encapsulation)
__base_price
Giá gốc của món.
Không cho phép truy cập trực tiếp từ bên ngoài.
__is_available
Trạng thái bán.
True: Đang bán.
False: Hết hàng.
3. Methods (Các phương thức)
Constructor
__init__(self, item_id, item_name, base_price)
Khởi tạo:
Mã món.
Tên món.
Giá gốc.
Trạng thái mặc định:
__is_available = True (Đang bán).
Getters / Setters
@property base_price
Trả về giá gốc hiện tại.
@base_price.setter
Kiểm tra:
Giá phải lớn hơn 0.
Nếu hợp lệ:
Cập nhật giá mới.
Nếu không hợp lệ:
In:
Giá đồ uống phải lớn hơn 0!
Giá cũ được giữ nguyên.
@property is_available
Trả về trạng thái bán hiện tại.
Instance Methods
toggle_availability(self)
Đảo trạng thái:
True → False
False → True
Dùng cho chức năng Hết hàng/Còn hàng.
calculate_selling_price(self)
Tính giá niêm yết:
Giá niêm yết = Giá gốc + (Giá gốc * service_charge)
Trả về giá sau khi cộng phụ phí.
Class Methods
update_service_charge(cls, new_rate)
Nhận:
cls
new_rate
Chức năng:
Cập nhật phụ phí dịch vụ chung cho toàn bộ hệ thống.
Static Methods
is_valid_item_id(item_code)
Kiểm tra định dạng mã món.
Điều kiện:
2 ký tự đầu là chữ in hoa.
2 ký tự cuối là chữ số.
Ví dụ hợp lệ:
CF01
TE05
JU10
Ví dụ không hợp lệ:
cf01
CF1
CF001
1234
Trả về:
True nếu hợp lệ.
False nếu không hợp lệ.
"""
class MenuItem:
    service_charge = 0.0
    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name
        self.__base_price = base_price
        self.__is_available = True
    @property
    def base_price(self):
        return self.__base_price
    @base_price.setter
    def base_price(self, new_price):
        if new_price > 0:
            self.__base_price = new_price
        else:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")
    @property
    def is_available(self):
        return self.__is_available
    def toggle_availability(self):
        self.__is_available = not self.__is_available
    def calculate_selling_price(self):
        return int(self.__base_price + self.__base_price * MenuItem.service_charge)
    @classmethod
    def update_service_charge(cls, new_rate):
        cls.service_charge = new_rate
    @staticmethod
    def is_valid_item_id(item_code):
        return (len(item_code) == 4 and item_code[:2].isalpha() and item_code[:2].isupper() and item_code[2:].isdigit())
menu_db = [
    MenuItem("CF01", "Cà Phê Đen", 30000),
    MenuItem("CF02", "Bạc Xỉu", 45000),
    MenuItem("TE01", "Trà Đào Cam Sả", 50000)
]
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
    print("1. Xem thực đơn & Giá niêm yết")
    print("2. Thêm món mới vào menu")
    print("3. Cập nhật trạng thái (Hết hàng/Còn hàng)")
    print("4. Điều chỉnh giá gốc của món")
    print("5. Cập nhật phụ phí dịch vụ toàn hệ thống")
    print("6. Thoát chương trình")
    print("======================================================")
    choice = input("Chọn chức năng (1-6): ")
    match choice:
        case "1":
            print("\n--- THỰC ĐƠN RIKKEI COFFEE ---")
            for index, item in enumerate(menu_db, start=1):
                status = "Đang bán" if item.is_available else "Hết hàng"
                print(f"{index}. Mã: {item.item_id} | Tên: {item.item_name} | Trạng thái: {status} | Giá niêm yết: {item.calculate_selling_price():,} VNĐ")
        case "2":
            print("\n--- THÊM MÓN MỚI VÀO MENU ---")
            item_id = input("Nhập mã món: ")
            if not MenuItem.is_valid_item_id(item_id):
                print("\nMã món không hợp lệ!")
                print("Mã món phải gồm 2 chữ cái in hoa và 2 chữ số. Ví dụ: CF01.")
                continue
            is_exist = False
            for item in menu_db:
                if item.item_id == item_id:
                    is_exist = True
                    break
            if is_exist:
                print("Mã món đã tồn tại!")
                continue
            item_name = input("Nhập tên món: ")
            base_price = int(input("Nhập giá gốc: "))
            menu_db.append(MenuItem(item_id, item_name, base_price))
            print("\nThêm món mới thành công!")
        case "3":
            print("\n--- CẬP NHẬT TRẠNG THÁI MÓN ---")
            item_id = input("Nhập mã món cần cập nhật: ")
            found = False
            for item in menu_db:
                if item.item_id == item_id:
                    item.toggle_availability()
                    status = "ĐANG BÁN" if item.is_available else "HẾT HÀNG"
                    print(f">> Đã cập nhật {item.item_name} thành {status}!")
                    found = True
                    break
            if not found:
                print("Không tìm thấy món!")
        case "4":
            print("\n--- ĐIỀU CHỈNH GIÁ GỐC CỦA MÓN ---")
            item_id = input("Nhập mã món cần đổi giá: ")
            found = False
            for item in menu_db:
                if item.item_id == item_id:
                    new_price = int(input("Nhập giá tiền mới: "))
                    old_price = item.base_price
                    item.base_price = new_price
                    if item.base_price != old_price:
                        print("Cập nhật giá gốc thành công!")
                    found = True
                    break
            if not found:
                print("Không tìm thấy món!")
        case "5":
            print("\n--- CẬP NHẬT PHỤ PHÍ DỊCH VỤ TOÀN HỆ THỐNG ---")
            print(f"Phụ phí hiện tại: {MenuItem.service_charge * 100:.0f}%")
            new_rate = float(input("Nhập phụ phí mới. Ví dụ 0.1 tương ứng 10%: "))
            MenuItem.update_service_charge(new_rate)
            print("Cập nhật phụ phí dịch vụ thành công!")
        case "6":
            print("Cảm ơn bạn đã sử dụng hệ thống Rikkei Coffee!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")