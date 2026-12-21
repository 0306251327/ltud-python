def tinhluong(gio, gia, hesotangca=1.5):
    giothuong = min(gio, 8)
    giotangca = max(gio - 8, 0)
    tien_thuong = giothuong * gia
    
    def tinhtientangca(giotangca):
        return giotangca * gia * hesotangca
    tientangca = tinhtientangca(giotangca)
    tongtien = tien_thuong + tientangca
    return tien_thuong, tientangca, tongtien

try: 
    gio = float(input("Nhập số giờ làm: "))
    gia = float(input("Nhập đơn giá mỗi giờ: "))
    
    if gio < 0 or gia < 0:
        print("Nhập giá trị hợp lệ!!!")
    else:
        tien_thuong, tientangca, tongtien = tinhluong(gio, gia)
        print(f"Tiền thưởng: {tien_thuong:.0f}")
        print(f"Tiền tăng ca: {tientangca:.0f}")
        print(f"Tổng tiền: {tongtien:.0f}")

except ValueError:
    print("Vui lòng nhập một số hợp lệ!!!!!")