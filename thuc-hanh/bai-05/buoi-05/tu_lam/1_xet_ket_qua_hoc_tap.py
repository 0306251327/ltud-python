import math
d1 = float(input("Nhap diem 1:"))
d2 = float(input("Nhap diem 2:"))
d3 = float(input("Nhap diem 3:"))

def tinhdiemtrungbinh(d1 : float , d2 : float , d3 : float): 
    return (d1 + d2 + d3) / 3

def dudieukien(d1,d2,d3 ):
    kq = tinhdiemtrungbinh(d1,d2,d3)
    if d1 < 3 or d2 < 3 or d3 < 3 or kq < 5:
        return False
    else:
        return True

print("Diem trung binh:", format(tinhdiemtrungbinh(d1,d2,d3), ".2f"))
if dudieukien(d1,d2,d3):
    print("Đạt")
else:
    print("Chưa đạt")
