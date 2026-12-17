import random

nguoi = input("Nhập lựa chọn (kéo, búa hoặc bao: )")

def maychon():
    return random.choice(["kéo", "búa", "bao"])

def xacdinhketqua(nguoi, may):
    if nguoi == may:
        return "Hòa"
    elif (nguoi == "kéo" and may == "bao") or (nguoi == "búa" and may == "kéo") or (nguoi == "bao" and may == "búa"):
        return "Thắng"
    else:
        return "Thua"
    
if(nguoi != "kéo" and nguoi != "búa" and nguoi != "bao"):
    print("Lựa chọn không hợp lệ!!!!!")
else:
    may = maychon()
    print("Máy chọn:", may)
    print(xacdinhketqua(nguoi, may))