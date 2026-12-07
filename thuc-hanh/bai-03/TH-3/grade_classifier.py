diem = float(input("Nhập điểm của bạn:"))
if not (0 <= diem <= 10):
    print("Điểm không hợp lệ")
elif diem >= 9:
    print("Xuất sắc")
elif diem >= 8:
    print("Giỏi")
elif diem >= 7:
    print("Khá")
elif diem >= 5:
    print("Trung bình")
else:
    print("Yếu")