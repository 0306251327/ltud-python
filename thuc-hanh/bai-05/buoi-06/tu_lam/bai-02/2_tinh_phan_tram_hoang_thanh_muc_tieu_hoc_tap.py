try: 
    dahoc = int(input("Nhập số phút đã học: "))
    muctieu = int(input("Nhập số phút mục tiêu: "))
    if muctieu <= 0:
        print("Số phút mục tiêu phải lớn hơn 0.")
    else:
        
        phantram = lambda dahoc, muctieu:min((dahoc / muctieu) * 100, 100)
        
        ketqua = phantram(dahoc, muctieu)
        print(f"Bạn đã hoàn thành {ketqua:.2f}%")
except ValueError:
    print("Vui lòng nhập một số nguyên.")