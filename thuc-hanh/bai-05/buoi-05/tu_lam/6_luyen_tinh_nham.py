import random

def taocauhoi(canduoi = 1, cantren = 20):
    a = random.randint(canduoi, cantren)
    b = random.randint(canduoi, cantren)    
    tong = a + b
    return a, b, tong
    

def chamcautraloi(traloi, dapan, diemdung = 10):
    if traloi == dapan:
        return diemdung
    else:
        return 0
        
a, b, dapan = taocauhoi()

print(f"Câu hỏi: {a} + {b} = ?")
traloi = int(input("Nhập câu trả lời của bạn: "))

if traloi == dapan:
    print("Chúc mừng bạn đã trả lời đúng!") 
else:
    print(f"Rất tiếc, câu trả lời đúng là: {dapan}")

diem = chamcautraloi(traloi, dapan)
print(f"Điểm: {diem}")