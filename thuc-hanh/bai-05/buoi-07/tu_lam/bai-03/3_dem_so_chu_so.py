while True:
    try:
        n = int(input("Nhập số nguyên dương n: "))
    except ValueError:
        print("Nhập số nguyên dương")
        continue

    if n < 0:
        print("Nhập số nguyên dương")
        continue

    break

dem = 0

if n == 0:
    dem = 1
else:
    while n > 0:
        n = n // 10
        dem += 1

print(dem)