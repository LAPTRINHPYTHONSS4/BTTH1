# Chức năng 1: Nhập tổng số tiền hóa đơn
tong_tien = int(input("Nhập tổng số tiền ban đầu của hóa đơn (VND): "))

# Chức năng 2: Tính số tiền giảm giá
if tong_tien >= 500000:
    giam_gia = tong_tien * 0.1  # Giảm 10%
else:
    giam_gia = 0  # Giảm 0%

# Chức năng 3: Tính số tiền thực tế và in ra màn hình
tien_phai_tra = tong_tien - giam_gia

print(f"Số tiền giảm giá: {int(giam_gia):,} VND")
print(f"Số tiền thực tế khách phải trả: {int(tien_phai_tra):,} VND")