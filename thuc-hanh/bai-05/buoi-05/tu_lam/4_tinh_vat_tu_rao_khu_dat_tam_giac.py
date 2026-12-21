import math

try:
    a = float(input("Nhập độ dài A: "))
    b = float(input("Nhập độ dài B: "))
    c = float(input("Nhập độ dài C: "))
    
except ValueError:
    print("Cần nhập số!!!!!")

def latamgiac(a,b,c):
    if a <= 0 or b <= 0 or c <= 0:
        return False
    if a + b <= c and b + c <= a and c + a <= b :
        return False
    return True 

def tinhkhudat(a,b,c):
    p = (a + b + c) / 2
    chuvi = a + b + c
    s = math.sqrt(p * (p - a) * (p - b) * (p - c))
    return chuvi, s

def tinhsocuon(chuvi,dodaicuon=10):
    canmua = math.ceil(chuvi / dodaicuon)
    return canmua

if latamgiac(a,b,c) == False:
    print("Không là tam giác!!!!!")
else:
    chuvi, s = tinhkhudat(a,b,c)
    canmua = tinhsocuon(chuvi)
    print("Chu vi:", format(chuvi, ".2f"))
    print("Diện tích:", format(s, ".2f"))
    print("Số cuộn cần mua:", canmua)