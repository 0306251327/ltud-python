while True:
    try:
        n = int(input("Nhap so duong n: "))
    except ValueError:
        print("Nhập số nguyên dương")
        continue
    if n <= 0:
        print("Nhập số nguyên dương")
        continue
    break

dem = 0

for i in range(3, n + 1, 3):
    print(i, end=" ")
    dem += 1

if dem == 0:
    print("Không có")