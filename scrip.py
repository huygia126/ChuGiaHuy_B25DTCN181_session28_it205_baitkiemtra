
class Product:
    def __init__(self, id: str, name: str, price: float, quantity_sold: int, discount: float, total_revenue: float, revenue_type: str):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = total_revenue
        self.revenue_type = revenue_type

    @staticmethod
    def calculate_revenue(price, quantity_sold, discount):
        total = price * quantity_sold - discount
        if total < 0:
            total = 0
        return total

    @staticmethod
    def classify_revenue(total_revenue):
        if total_revenue < 5_000_000:
            return 'Thấp'
        elif total_revenue < 20_000_000:
            return 'Trung bình'
        elif total_revenue < 50_000_000:
            return 'Khá'
        else:
            return 'Giỏi'

class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self):
        while True:
            id_new = input('Mời bạn nhập mã mới: ').strip().upper()
            if id_new == '':
                print('Mã không được để trống')
                continue
            if any(p.id == id_new for p in self.products):
                print('Mã không được trùng')
                continue
            break
        while True:
            new_name = input('Mời bạn nhập tên mới: ').strip().title()
            if new_name == '':
                print('Tên không được để trống')
                continue
            break
        while True:
            try:
                new_price = float(input("Nhập giá bán cho sản phẩm mới: "))
                if new_price < 0:
                    print('Giá bán không hợp lệ!')
                    continue
                break
            except ValueError:
                print('Giá phải là số')
        while True:
            try:
                new_quantity = int(input('Nhập số lượng hàng mới: '))
                if new_quantity < 0 or new_quantity > 10000:
                    print('Số lượng không hợp lệ')
                    continue
                break
            except ValueError:
                print('Số lượng phải là số nguyên')
        while True:
            try:
                new_discount = float(input('Nhập giảm giá: '))
                if new_discount < 0:
                    print('Không hợp lệ')
                    continue
                break
            except ValueError:
                print('Giảm giá phải là số')
        new_total = Product.calculate_revenue(new_price, new_quantity, new_discount)
        new_type = Product.classify_revenue(new_total)
        new_product = Product(id_new, new_name, new_price, new_quantity, new_discount, new_total, new_type)
        self.products.append(new_product)
        print("Thêm thành công!")

    def show_all(self):
        print('--- DANH SÁCH SẢN PHẨM ---')
        print('Mã sản phẩm  | Tên sản phẩm  | Giá bán   | Số lượng đã bán   | Giảm giá  | Tổng doanh thu    | Loại doanh thu    |')
        for p in self.products:
            print(f'{p.id}   | {p.name}   | {p.price}  | {p.quantity_sold}  | {p.discount}   | {p.total_revenue}  | {p.revenue_type}   |')
    def update_product(self):
        while True:
            id_new = input('Mời bạn nhập mã mới: ').strip().upper()
            if id_new == '':
                print('Mã không được để trống')
                continue
            product = next((p for p in self.products if p.id == id_new), None)
            if product is None:
                print('Mã không tồn tại!')
                continue
            break
        while True:
            try:
                new_price = float(input("Nhập giá bán cho sản phẩm mới: "))
                if new_price < 0:
                    print('Giá bán không hợp lệ!')
                    continue
                break
            except ValueError:
                print('Giá phải là số')
        while True:
            try:
                new_quantity = int(input('Nhập số lượng hàng mới: '))
                if new_quantity < 0 or new_quantity > 10000:
                    print('Số lượng không hợp lệ')
                    continue
                break
            except ValueError:
                print('Số lượng phải là số nguyên')
        while True:
            try:
                new_discount = float(input('Nhập giảm giá: '))
                if new_discount < 0:
                    print('Không hợp lệ')
                    continue
                break
            except ValueError:
                print('Giảm giá phải là số')
        product.price = new_price
        product.quantity_sold = new_quantity
        product.discount = new_discount
        product.total_revenue = Product.calculate_revenue(new_price, new_quantity, new_discount)
        product.revenue_type = Product.classify_revenue(product.total_revenue)
        print('Cập nhật thành công!')
    def delete_product(self):
        while True:
            id_new = input('Mời bạn nhập mã mới: ').strip().upper()
            if id_new == '':
                print('Mã không được để trống')
                continue
            product = next((p for p in self.products if p.id == id_new), None)
            if product is None:
                print('Mã không tồn tại!')
                continue
            break
        yesorno = input('Bạn có chắc muốn xóa sản phẩm này không? (Y/N):').strip().upper()
        if yesorno == 'Y':
            self.products.remove(product)
            print("Xóa thành công!")
        else:
            print("Đã hủy thao tác xóa!")
    def search_product(self):
        while True:
            id_new = input('Mời bạn nhập mã mới: ').strip().upper()
            if id_new == '':
                print('Mã không được để trống')
                continue
            product = next((p for p in self.products if p.id == id_new), None)
            if product is None:
                print('Không tìm thấy sản phẩm phù hợp!')
                continue
            break
        print('--- DANH SÁCH SẢN PHẨM ---')
        print('Mã sản phẩm  | Tên sản phẩm  | Giá bán   | Số lượng đã bán   | Giảm giá  | Tổng doanh thu    | Loại doanh thu    |')
        print(f'{product.id}   | {product.name}   | {product.price}  | {product.quantity_sold}  | {product.discount}   | {product.total_revenue}  | {product.revenue_type}   |')

    def statistics(self):
        a =0
        b=0
        c=0
        d=0
        for i in self.products:
            if Product.classify_revenue(i.total_revenue) == 'Thấp':
                a += 1
            elif Product.classify_revenue(i.total_revenue) == 'Trung bình':
                b += 1
            elif Product.classify_revenue(i.total_revenue) == 'Khá':
                c += 1
            else:
                d += 1
        print(f'Thấp: {a}   | Trung bình: {b}   | Khá: {c}  | Giỏi: {d} |')

if __name__ == '__main__':
    manager = ProductManager()
    while True:
        choice = int(input('''
================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thống kê doanh thu
7. Thoát
=====================================
Nhập lựa chọn của bạn:  '''))
        match choice:
            case 1:
                manager.show_all()
            case 2:
                manager.add_product()
            case 3:
                manager.update_product()
            case 4:
                manager.delete_product()
            case 5:
                manager.search_product()
            case 6:
                manager.statistics()
            case 7:
                print("Tạm biệt và hẹn gặp lại...!")
                break
            case _:
                print('Bạn đã nhập sai định dạng!')



                    



    