class HouseholdBill:
    def __init__(self, id, owner_name, address, electric_usage, electric_price, water_usage, water_price, service_fee):
        self.id = id
        self.owner_name = owner_name
        self.address = address
        self.electric_usage = electric_usage
        self.electric_price = electric_price
        self.water_usage = water_usage
        self.water_price = water_price
        self.service_fee = service_fee
        self.total_bill = self.calculate_total_bill()    
        self.bill_type = self.classify_bill()
        
    def calculate_total_bill(self):
        return self.electric_usage * self.electric_price + self.water_usage * self.water_price + self.service_fee
    
    def classify_bill(self):
        if self.total_bill < 500000:
            return "Thấp"
        elif self.total_bill < 1500000:
            return "Trung bình"
        elif self.total_bill < 3000000:
            return "Cao"
        else:
            return "Rất cao"
    
class HouseholdBillManager:
    def __init__(self):
        self.bills = []
        
    def _get_float_input(self, prompt):
        while True:
            val = input(prompt).strip()
            if not val:
                return 0.0
            try:
                f_val = float(val)
                if f_val < 0:
                    print("Giá trị phải lớn hơn hoặc bằng 0")
                else:
                    return f_val
            except ValueError:
                print("Vui lòng nhập một số hợp lệ.")
                
    def add_bill(self):
        while True:
            id = input("Nhập mã hộ gia đình: ").strip().upper()
            if not id:
                print("Mã hộ gia đình không được bỏ trống.")
                continue
            if any(b.id == id for b in self.bills):
                print("Mã hộ gia đình đã tồn tại.")
                continue
            break
            
        while True:
            owner_name = input("Nhập tên chủ hộ gia đình: ").strip().title()
            if not owner_name:
                print("Tên chủ hộ không được để trống.")
                continue
            break
        
        while True:
            address = input("Nhập địa chỉ: ").strip().title()
            if not address:
                print("Không được để trống địa chỉ.")
                continue
            break
            
        electric_usage = self._get_float_input("Nhập số điện đã sử dụng: ")
        electric_price = self._get_float_input("Nhập số đơn giá điện: ")
        water_usage = self._get_float_input("Nhập số nước đã sử dụng: ")
        water_price = self._get_float_input("Nhập đơn giá nước đã sử dụng: ")
        service_fee = self._get_float_input("Nhập giá dịch vụ: ")
            
        bill = HouseholdBill(id, owner_name, address, electric_usage, electric_price, water_usage, water_price, service_fee)
        self.bills.append(bill)
        print("Thêm hóa đơn thành công.\n")
        
    def show_all(self):
        if not self.bills:
            print("Danh sách hóa đơn điện nước đang rỗng!\n")
            return
        print("=" * 35)
        for b in self.bills:
            print(f"""Mã hộ gia đình: {b.id}
Tên chủ hộ: {b.owner_name}
Địa chỉ: {b.address}
Số điện: {b.electric_usage}
Đơn giá điện: {b.electric_price}
Số nước: {b.water_usage}
Đơn giá nước: {b.water_price}
Phí dịch vụ: {b.service_fee}
Tổng tiền: {b.total_bill}
Phân loại dịch vụ: {b.bill_type}""")
            print("=" * 35)
            print("")
            
    def update_bill(self):
        while True:
            id = input("Nhập mã hộ gia đình cần cập nhật: ").strip().upper()
            if not id:
                print("Mã hộ gia đình không được để trống.")
                continue
            break
            
        bill = next((b for b in self.bills if b.id == id), None)
        if not bill:
            print("Không tìm thấy hóa đơn điện nước cần cập nhật!")
            return
        
        bill.electric_usage = self._get_float_input("Nhập số điện sử dụng mới: ")
        bill.electric_price = self._get_float_input("Nhập giá điện mới: ")
        bill.water_usage = self._get_float_input("Nhập số nước sử dụng mới: ")
        bill.water_price = self._get_float_input("Nhập giá nước mới: ")
        bill.service_fee = self._get_float_input("Nhập phí dịch vụ mới: ")
        
        bill.total_bill = bill.calculate_total_bill()
        bill.bill_type = bill.classify_bill()
        
        print("Cập nhật thông tin hóa đơn thành công.")
        
    def delete_bill(self):
        while True:
            id = input("Nhập mã hộ gia đình cần xóa: ").strip().upper()
            if not id:
                print("Mã hộ gia đình không được để trống.")
                continue
            break
            
        bill = next((b for b in self.bills if b.id == id), None)
        if not bill:
            print("Không tìm thấy hóa đơn điện nước cần xóa!")
            return
            
        choice = input("Xác nhận xóa (y/n)? ").strip().lower()
        if choice == "y":
            self.bills.remove(bill)
            print("Xóa hóa đơn thành công.")
        else:
            print("Đã hủy thao tác xóa.")
        
    def search_bill(self):
        id = input("Nhập mã hộ gia đình cần tìm: ").strip().upper()
        bill = next((b for b in self.bills if b.id == id), None)
        if not bill:
            print("Không tìm thấy hóa đơn điện nước!")
            return
        
        print("=" * 35)
        print(f"""Mã hộ gia đình: {bill.id}
Tên chủ hộ: {bill.owner_name}
Địa chỉ: {bill.address}
Số điện: {bill.electric_usage}
Đơn giá điện: {bill.electric_price}
Số nước: {bill.water_usage}
Đơn giá nước: {bill.water_price}
Phí dịch vụ: {bill.service_fee}
Tổng tiền: {bill.total_bill}
Phân loại dịch vụ: {bill.bill_type}""")
        print("=" * 35)
        print("")

def main():
    data = HouseholdBillManager()
    while True:
        menu = input("""================ MENU ================
1. Hiển thị danh sách hóa đơn điện nước
2. Thêm hóa đơn điện nước mới
3. Cập nhật hóa đơn điện nước
4. Xóa hóa đơn điện nước
5. Tìm kiếm hóa đơn
6. Thoát
=====================================
Nhập lựa chọn của bạn: """).strip()
    
        match menu:
            case "1":
                print("===CHỨC NĂNG 1: HIỂN THỊ HÓA ĐƠN ĐIỆN NƯỚC===")
                data.show_all()
            case "2":
                print("===CHỨC NĂNG 2: THÊM HÓA ĐƠN ĐIỆN NƯỚC MỚI===")
                data.add_bill()
            case "3":
                print("===CHỨC NĂNG 3: CẬP NHẬT HÓA ĐƠN===")
                data.update_bill()
            case "4":
                print("===CHỨC NĂNG 4: XÓA HÓA ĐƠN===")
                data.delete_bill()
            case "5":
                print("===CHỨC NĂNG 5: TÌM KIẾM HÓA ĐƠN===")
                data.search_bill()
            case "6":
                print("Đã thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn lại (1-6).")

if __name__ == "__main__":
    main()