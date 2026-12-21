import math

SUC_CHUA_MAC_DINH = 6

def tinhdonggoi(sobanh, succhua = SUC_CHUA_MAC_DINH):
    if sobanh == 0:
        return 0
    sohop = math.ceil(sobanh / succhua)
    chotrong = sohop * succhua - sobanh
    
    return sohop, chotrong
if __name__ == "__main__":
    sohop, chotrong = tinhdonggoi(14)
    
    print(sohop, chotrong)