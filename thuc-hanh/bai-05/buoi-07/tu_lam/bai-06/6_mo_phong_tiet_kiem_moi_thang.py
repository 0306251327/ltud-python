
while True:
    try:
        muc_tieu = int(input("Nhập mục tiêu: "))
        tien_gui = int(input("Nhập tiền gửi mỗi tháng: "))
    except ValueError:
        print("Nhập số nguyên dương")
        continue

    if muc_tieu <= 0 or tien_gui <= 0:
        print("Nhập số nguyên dương")
        continue

    break

tong = 0
thang = 0

while tong < muc_tieu:
    tong += tien_gui
    thang += 1

print(thang)
print(tien_gui * thang)
