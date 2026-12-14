import math
d1 = float(input("Nhap diem 1:"))
d2 = float(input("Nhap diem 2:"))
d3 = float(input("Nhap diem 3:"))

def tinhdiemtrungbinh(d1 : float , d2 : float , d3 : float): 
    return (d1 + d2 + d3) / 3

def dudieukien(d1,d2,d3 ):
    return tinhdiemtrungbinh(d1,d2,d3)

print(tinhdiemtrungbinh(d1,d2,d3))
if d1 < 3 and d2 < 3 and d3 < 3 :
    print("Chua dat!!!!!!")
elif tinhdiemtrungbinh < 5:
    print("Chua dat!!!!")
else:
    print("Dat!!!!!")