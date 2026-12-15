try:
    tuoi = int(input("Nhập tuổi của bạn: "))
    gia = int(input("Nhập giá gốc: "))
    
except ValueError:
    print("Vui lòng nhập số nguyên không âm")
    
else:
    if tuoi < 0 or gia < 0:
        print("Vui lòng nhập số nguyên không âm")
        
def tinhgiave(tuoi, giagoc=80000):
    if tuoi <= 12:
        return giagoc * 0.5
    elif tuoi > 59:
        return giagoc * 0.7
    else:
        return giagoc

print(int(tinhgiave(tuoi)))
print(int(tinhgiave(tuoi, giagoc=gia)))