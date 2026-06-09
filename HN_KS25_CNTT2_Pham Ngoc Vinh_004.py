hoa_don = [{
    "id": "HD001",
    "product_name": "Ban Phim co corsair",
    "product_price": 1800000,
    "quanlity": 2,
    "voucher": 200000,
    "total_price": 3740000
}]

def total_price(a,b,c):
    return ((int(a) * int(b))- int(c)) * 1.1

def ploai(hoa_don):
    if total_price< 1000000:
        return "Hoa don phan loại nhỏ",
    elif total_price >= 1000000 and total_price < 5000000:
        return "Hoa don phan loại vừa",
    elif total_price >= 5000000 and total_price < 15000000:
        return "Hoa don phan loại lớn",
    else:
        return "Hoa don phan loại Cao cấp"
# 1. hiển thị danh sách hoá đơn

def display_hoadon(hoa_don):
    print("==== DANH SACH HOA DON: ====")
    print("Ma HD\tSan pham\tDon gia\tSo luong\tGiam gia\tTong tien\tPhan loai")
    for i in hoa_don:
        print(f"{i['id']}\t{i['product_name']}\t{i['product_price']}\t{i['quanlity']}\t{i['voucher']}\t{i['total_price']}\t{ploai(hoa_don)}")

def add_hoadon(hoa_don):
    while True:
        if len(hoa_don) >= 100:
            print("So luong hoa don da dat toi da")
            id = input("Nhap ma hoa don: ")
            if id == "":
                print("Ma hoa don khong duoc de trong")
                continue
            else:
                for i in hoa_don:
                    if id == i['id']:
                        print("Ma hoa don da ton tai")
                        continue
                break
    while True:
        product_name = input("Nhap ten san pham: ")
        if product_name == "":
            print("Ten san pham khong duoc de trong")
            continue
        else:
            break
    while True:
        product_price = input("Nhap gia san pham: ")
        if product_price == "":
            print("Gia san pham khong duoc de trong")
            continue
        elif not product_price.isdigit():
            print("Gia san pham phai la so")
            continue
        else:
            break
    while True:
        quanlity = input("Nhap so luong: ")
        if quanlity == "":
            print("So luong khong duoc de trong")
            continue
        elif not quanlity.isdigit():
            print("So luong phai la so")
            continue
        else:
            break
    while True:
        voucher = input("Nhap so tien giam gia: ")
        if voucher == "":
            print("So tien giam gia khong duoc de trong")
            continue
        elif not voucher.isdigit():
            print("So tien giam gia phai la so")
            continue
        else:
            break
    while True:
        total_price = total_price(product_price, quanlity, voucher)
        if total_price == "":
            print("Tong tien khong duoc de trong")
            continue
        elif not total_price.isdigit():
            print("Tong tien phai la so")
            continue
        else:
            break
    hoa_don.append({
        "id": id,
        "product_name": product_name,
        "product_price": product_price,
        "quanlity": quanlity,
        "voucher": voucher,
        "total_price": total_price
    })
# 3. cập nhật thông tin hoá đơn
def update_hoadon(hoa_don):
    while True:
        id = input("Nhap ma hoa don can cap nhat: ")
        if id == "":
            print("Ma hoa don khong duoc de trong")
            continue
        else:
            for i in hoa_don:
                if id == i['id']:
                    break
            else:
                print("Khong tim thay ma hoa don can cap nhat")
                continue
    while True:
        product_price = input("Nhap gia san pham: ")
        if product_price == "":
            print("Gia san pham khong duoc de trong")
            continue
        elif not product_price.isdigit():
            print("Gia san pham phai la so")
            continue
        else:
            break
    while True:
        quanlity = input("Nhap so luong: ")
        if quanlity == "":
            print("So luong khong duoc de trong")
            continue
        elif not quanlity.isdigit():
            print("So luong phai la so")
            continue
        else:
            break
    while True:
        voucher = input("Nhap so tien giam gia: ")
        if voucher == "":
            print("So tien giam gia khong duoc de trong")
            continue
        elif not voucher.isdigit():
            print("So tien giam gia phai la so")
            continue
        else:
            break
        while True:
            total_price = total_price(product_price, quanlity, voucher)
            if total_price == "":
                print("Tong tien khong duoc de trong")
                continue
            elif not total_price.isdigit():
                print("Tong tien phai la so")
                continue
            else:
                break
    i['product_price'] = product_price
    i['quanlity'] = quanlity
    i['voucher'] = voucher
    i['total_price'] = total_price
    print("Cap nhat hoa don thanh cong")
    

# 4. xóa hoá đơn
def del_hoadon(hoa_don):
    while True:
        id = input("Nhap ma hoa don can xoa: ")
        if id == "":
            print("Ma hoa don khong duoc de trong")
            continue
        else:
            for i in hoa_don:
                if id == i['id']:
                    break
            else:
                print("Khong tim thay ma hoa don can xoa")
                continue
    while True:
        confirm = input("Ban co chac muon huy va xoa hoa don nay khong? (Y/N): ")
        if confirm == "":
            print("Lua chon khong duoc de trong")
            continue
        elif confirm not in ["Y", "N"]:
            print("Lua chon phai la Y hoac N")
            continue
        else:
            break
    if confirm == "Y":
        hoa_don.remove(i)
        print("Xoa hoa don thanh cong")
    else:
        print("Huy xoa hoa don")

def main(): 
    while True:
        while True:
            print("==== MENU ====")
            print("1. Hien thi danh sach hoa don")
            print("2. Them hoa don moi")
            print("3. Cap nhat thong tin hoa don")
            print("4. Xoa hoa don")
            print("5. Tim kiem hoa don theo ma HD")
            print("6. Tong hop doanh thu theo phan loai")
            print("7. Sap xep hoa don theo tong tien")
            print("8. Thoat chuong trinh")
            choose = input("Nhap lua chon cua ban: ")
        match choose:
            case "1":
                display_hoadon(hoa_don)
            case "2":
                add_hoadon(hoa_don)
            case "3":
                update_hoadon(hoa_don)
            case "4":
                delete_hoadon(hoa_don)
            case "5":
                pass
            case "6":
                pass
            case "7":
                pass
            case "8":
                print("Thoat chuong trinh")
                break
main()