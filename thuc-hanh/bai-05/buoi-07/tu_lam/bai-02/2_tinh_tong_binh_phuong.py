while True:
    try:
        n = int(input("Nhập số nguyên dương n: "))
    except ValueError:
        print("Nhập số nguyên dương")
        continue
    if n <= 0:
        print("Nhập số nguyên dương")
        continue
    break

tong = 0
i = 1

while i <= n:
    tong += i * i
    i += 1
print(tong)