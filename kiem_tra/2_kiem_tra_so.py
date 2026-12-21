import math
def la_so_chinh_phuong(n):
    if n == sqrt(pow(n)):
        return True
    else:
        return False
    
def la_so_nguyen_to(n):
    if n < 2 or n > 100:
        return False
    else:
        if n == 2 or n == 3 or n == 5 or n == 7:
            return True
        elif n % 3 ==0:
            return False
        else:
            return True
    
n = int(input("Nhập số nguyên n: "))

if la_so_chinh_phuong(n):
     print("True")
else:
    print("False")

if la_so_nguyen_to(n):
    print("True")
else:
    print("False")