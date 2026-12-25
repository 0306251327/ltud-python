n = int(input("Nhập số nguyên: "))

ds_c = range(0,n*5,5)
ds_f = map(lambda c: c*9/5 +32)

for stt, f in enumerate(ds_c)