try:
    so_nguyen = int(input("Nhập số nguyên:"))
except ValueError:
    print("Cần nhập số nguyên")
else:
    if so_nguyen % 2 == 0:
        print("Chẵn!!!!!")
    else:
        print("Lẽ!!!!!!")