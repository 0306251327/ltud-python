try:
    soSP = int(input("Nhập số sản phẩm: "))
    sploi = int(input("Nhập số sản phẩm lỗi: "))
    if soSP <= 0 or sploi < 0 or sploi > soSP:
        print("Vui lòng nhập dữ liệu hợp lệ")
except ValueError:
    print("Vui lòng nhập số nguyên không âm")

def phantichlohang(soSP, sploi):
    sosamphamdat = soSP - sploi
    
    tyleloi = sploi / soSP * 100
    
    if tyleloi <= 5:
        return sosamphamdat, tyleloi, True
    else:   
        return sosamphamdat, tyleloi, False

print("Số sản phẩm đạt:", phantichlohang(soSP, sploi)[0])
print("Tỷ lệ sản phẩm lỗi:", format(phantichlohang(soSP, sploi)[1], ".2f"), "%")
if phantichlohang(soSP, sploi)[2]:
    print("Đạt yêu cầu!!!!!!")
else:
    print("Không đạt yêu cầu!!!!!!")