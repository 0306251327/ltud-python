try:
    a = float(input("Nhập độ dài A: "))
    b = float(input("Nhập độ dài B: "))
    c = float(input("Nhập độ dài C: "))
    
except ValueError:
    print("Cần nhập số!!!!!")
else:
    
    if a <= 0 or b <= 0 or c <= 0:
        print("Không được âm!!!!!")
    elif a + b > c and b + c > a and c + a > b :
        print("Hợp lệ!!!!!")
        if a == b and b == c :
            print("Đều!!!!")
        else:
            x,y,z = sorted([a,b,c])
            if abs(x * x + y * y - z * z) < 0.0001:
                if x == y:
                    print("Vuông cân!!!!!")
                else:
                    print("Vuông!!!!!")
            elif a == b or b == c or a == c:
                print("Cân!!!!")
            else:
                print("Thường!!!!!")
    else:
        print("Không hợp lệ!!!!!")