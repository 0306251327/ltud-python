tong = 0
dem = 0

while True:
    try:
        diem = float(input("Nhập điểm: "))
    except ValueError:
        print("Nhập số thực")
        continue

    if diem == -1:
        break

    if diem < 0 or diem > 10:
        continue

    tong += diem
    dem += 1

print(dem)

if dem == 0:
    print("Không có điểm")
else:
    tb = tong / dem
    print(f"{tb:.2f}")
