import gui_xe as gx

try:
    gio = int(input("Nhập số giờ gửi xe: "))
    if gio < 0:
        print("Số giờ gửi xe không được âm.")
    else:
        tien_gui = gx.phi(gio)
        print(f"Số tiền gửi xe là: {tien_gui} đồng")
except ValueError:
    print("Vui lòng nhập một số nguyên.")