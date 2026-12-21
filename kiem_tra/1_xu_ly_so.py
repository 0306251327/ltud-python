try:
    n = int(input("Nhập số nguyên dương có 3 chữ số: "))
    if n < 100 or n> 999:
        print("Dữ liệu không hợp lệ!!!")
    else:
        tram = n // 100
        chuc = n // 10 % 10
        don_vi = n % 10
        tong = tram + chuc + don_vi
        dao = don_vi*100 + chuc *10 + tram
        Armstrong = tram ** 3 + chuc ** 3 + don_vi ** 3 ==n
        print(dao)
        print(tong)
        if n == dao:
            print("True")
        else:
            print("False")
        print(Armstrong)
        
except ValueError:
    print("Dữ liệu không hợp lệ!!!!!")