from hoc_tap.tinh_diem import tinh_trung_binh
from hoc_tap.xep_loai import xep_loai

a = float(input("Nhập điểm thứ nhất: "))
b = float(input("Nhập điểm thứ hai: "))
c = float(input("Nhập điểm thứ ba: "))

diem = tinh_trung_binh(a, b, c)

print(f"{diem:.2f}")
print(xep_loai(diem))