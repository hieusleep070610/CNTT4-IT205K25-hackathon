transaction_list = [
    {'id':'TX001','note':'Thu tien ban hang thang 5','type':'Thu','price':2000000,'bill':10,'real_price':2200000,'sort':'Vừa'},
    {'id':'TX002','note':'Nhap hang','type':'Thu','price':1000000,'bill':10,'real_price':1100000,'sort':'Nhỏ'},
    {'id':'TX003','note':'Thu tien ban hang thang 7','type':'Thu','price':20000000,'bill':10,'real_price':22000000,'sort':'Lớn'}
]
# Hàm hiển thị danh sách
def display_list():
    print("Danh sách giao dịch")
    print("Mã TX | Nội dung | Loại (Thu/Chi) | Số tiền gốc | Thuế suất | Số tiền thực tế | Phân loại quy mô")
    for transaction in transaction_list:
        print(f"{transaction['id']} | {transaction['note']} | {transaction['type']} | {transaction['price']} | {transaction['bill']} | {transaction['real_price']} | {transaction['sort']}")

# Hàm tính tiền thực tế
def cal_real_price(price,bill):
    return round(price * (1 + bill / 100),0)

#
def sort_transaction(real_price):
    if real_price >= 50000000:
        return 'Rất lớn'
    elif real_price >= 10000000:
        return 'Lớn'
    elif real_price >= 2000000:
        return 'Vừa'
    else:
        return 'Nhỏ'
# Hàm ghi nhận giao dịch
def add_transaction():
    new_id = input("Nhập id của giao dịch mới:")
    new_note = input("Nhập ghi chú cho giao dịch mới:")
    new_type = input("Nhập loại giao dịch:")
    new_price = int(input("Nhập số tiền phát sinh:"))
    new_bill = int(input("Nhập thuế của giao dịch:"))
    new_real_price = cal_real_price(new_price,new_bill)
    new_sort = sort_transaction(new_real_price)
    new_transaction = {
        'id':new_id,
        'note':new_note,
        'type':new_type,
        'price':new_price,
        'bill':new_bill,
        'real_price':new_real_price,
        'sort': new_sort
    }
    transaction_list.append(new_transaction)
    print("Ghi nhận giao dịch thành công")

def update_trasaction():
    update_id = input("Nhập id giao dịch muốn cập nhật:")
    found = False 
    for transaction in transaction_list:
        if transaction['id'] == update_id:
            update_note = input("Nhập ghi chú cho giao dịch:")
            update_type = input("Nhập loại giao dịch:")
            update_price = int(input("Nhập số tiền phát sinh:"))
            update_bill = int(input("Nhập thuế của giao dịch:"))
            update_real_price = cal_real_price(update_price,update_bill)
            update_sort = sort_transaction(update_real_price)
 
            transaction['note'] = update_note
            transaction['type'] = update_type
            transaction['price'] = update_price
            transaction['bill'] = update_bill
            transaction['real_price'] = update_real_price
            transaction['sort'] = update_sort

            print("Cập nhật thành công")
            found = True
            break
    if found == False:
        print("Không tìm thấy giao dịch trên")
def remove_transaction():
    remove_id = input("Nhập mã giao dịch muốn xoá:")
    found = False
    for transaction in transaction_list:
        if transaction['id'] == remove_id:
            choose = input("""Bạn có chắc muốn xoá giao dịch tài chính này không? (Y(để xoá)/ký tự bất kỳ(huỷ xoá))""")
            match choose:
                case 'Y':
                    transaction_list.remove(transaction)
                    print("Xoá thành công")
                case _:
                    print("Huỷ tác vụ xoá")
            found = True
            break
    if found == False:
        print("Không tìm thấy giao dịch trên") 
# Hàm tìm kiếm
def find_transaction():
    find_id = input("Nhập id giao dịch muốn tìm kiếm:")
    found = False
    for transaction in transaction_list:
        if transaction['id'] == find_id:
            print("Thông tin giao dịch")
            print(f"{transaction['id']} | {transaction['note']} | {transaction['type']} | {transaction['price']} | {transaction['bill']} | {transaction['real_price']} | {transaction['sort']}")
            found == True
            break
    if found == False:
        print("Không tìm thấy giao dịch trên") 
# Hàm thống kê dòng tiền
def count_sort():
    huge = 0
    big = 0
    normal = 0
    small = 0
    for transaction in transaction_list:
        if transaction['sort'] == 'Rất lớn':
            huge += 1
        elif transaction['sort'] == 'Lớn':
            big += 1
        elif transaction['sort'] == 'Vừa':
            normal += 1
        else:
            small += 1
    print(f"Số lượng giao dịch rất lớn là:{huge}")
    print(f"Số lượng giao dịch lớn là:{big}")
    print(f"Số lượng giao dịch vừa là:{normal}")
    print(f"Số lượng giao dịch nhỏ là:{small}")
while True:
    options = input("""Quản lý danh sách giao dịch thu chi và kiểm soát dòng tiền
1. Hiển thị nhật ký giao dịch
2. Ghi nhận giao dịch mới
3. Cập nhật chứng từ giao dịch
4. Xoá giao dịch lỗi
5. Tìm kiếm giao dịch
6. Thống kê tổng dòng tiền
7. Thoát 
Vui lòng nhập lựa chọn(1-7):""")
    match options:
        case '1':
            display_list()
        case '2':
            add_transaction()
        case '3':
            update_trasaction()
        case '4':
            remove_transaction()
        case '5':
            find_transaction()
        case '6':
            count_sort()
        case '7':
            print("Kết thúc chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")
