import thoi_gian

try:
    tongphut = int(input("Nhập tổng số phút: "))
    gio, phut = thoi_gian.tachgiophut(tongphut)
    print(f"{gio} giờ {phut} phút")
except ValueError:
    print("Vui lòng nhập một số nguyên.")