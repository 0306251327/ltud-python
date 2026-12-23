
while True:
    try:
        a = int(input("Nhập số nguyên dương a: "))
        b = int(input("Nhập số nguyên dương b: "))
    except ValueError:
        print("Nhập số nguyên dương")
        continue

    if a <= 0 or b <= 0:
        print("Nhập số nguyên dương")
        continue

    break

i = max(a, b)

while True:
    if i % a == 0 and i % b == 0:
        print(i)
        break
    i += 1
