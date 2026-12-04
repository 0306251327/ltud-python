so_quyen = int(input("Số quyển vở: "))
suc_chua = int(input("Sức chứa mỗi thùng: "))

so_thung_day=so_quyen//suc_chua
so_vo_le=so_quyen%suc_chua

can_them_thung = so_vo_le > 0

print("Số thùng đầy:" , so_thung_day)
print("Số vở còn dư:",so_vo_le)
print("Có cần thêm thùng không:", can_them_thung)