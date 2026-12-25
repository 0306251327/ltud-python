try:
    n = int(input("Nhập số nguyên dương n: "))

    if n <= 0:
        print("Nhập số nguyên dương!!!")
    else:
        for i in range(n,0,-1):
            print(i)
except ValueError:
    print("Nhập số nguyên!!!!")