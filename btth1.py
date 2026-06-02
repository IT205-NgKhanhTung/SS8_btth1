tieu_de_video = ""
mo_ta_video = ""
danh_sach_hashtag = []

while True:
    print("\n====== HỆ THỐNG KIỂM DUYỆT NỘI DUNG TIKTOK ======")
    print("1. Nhập và chuẩn hóa dữ liệu video")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")
    
    lua_chon = input("Chọn chức năng (1-5): ").strip()
    
    if lua_chon == "1":
        tieu_de_video = input("Nhập tiêu đề video: ").strip()
        if tieu_de_video == "":
            print("Tiêu đề video không được rỗng")
            continue
            
        mo_ta_video = input("Nhập mô tả video: ").strip()
        if mo_ta_video == "":
            print("Mô tả video không được rỗng")
            continue
            
        hash_nhap = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ").strip()
        danh_sach_hashtag = [h.strip().lower() for h in hash_nhap.split(",") if h.strip()]
        print("Đã lưu dữ liệu video thành công.")
        
    elif lua_chon == "2":
        ten_nhap = input("Nhập tên tài khoản ban đầu: ").strip()
        if ten_nhap == "":
            print("Tên tài khoản không được rỗng")
            continue
            
        ten_chuan_hoa = ten_nhap.lower().replace(" ", ".")
        if not ten_chuan_hoa.startswith("@"):
            ten_chuan_hoa = "@" + ten_chuan_hoa
            
        print(f"Tên tài khoản sau khi được chuẩn hóa: {ten_chuan_hoa}")
        
    elif lua_chon == "3":
        hashtag_kiem_tra = input("Nhập hashtag cần kiểm tra: ").strip()
        
        if hashtag_kiem_tra == "":
            print("Hashtag không được rỗng")
            continue
            
        hop_le = True
        if not hashtag_kiem_tra.startswith("#"):
            print("Hashtag phải bắt đầu bằng ký tự #")
            hop_le = False
        elif " " in hashtag_kiem_tra:
            print("Hashtag không được chứa khoảng trắng")
            hop_le = False
        elif len(hashtag_kiem_tra) < 3:
            print("Hashtag phải có ít nhất 2 ký tự (bao gồm cả ký tự #)")
            hop_le = False
            
        if hop_le:
            chuoi_ky_tu = hashtag_kiem_tra[1:]
            for ky_tu in chuoi_ky_tu:
                if not (ky_tu.isalnum() or ky_tu == "_"):
                    print("Hashtag chỉ được sử dụng chữ cái, chữ số và dấu gạch dưới")
                    hop_le = False
                    break
                    
        if hop_le:
            print("Hashtag hợp lệ, hiển thị thông báo")
            hashtag_tim = hashtag_kiem_tra.lower()
            if hashtag_tim in danh_sach_hashtag:
                print(f"Tìm thấy {hashtag_kiem_tra} trong danh sách hashtag hiện tại của video.")
            else:
                print(f"Không tìm thấy {hashtag_kiem_tra} trong danh sách hashtag hiện tại của video.")
                
    elif lua_chon == "4":
        if mo_ta_video == "":
            print("Dữ liệu mô tả video hiện đang trống. Vui lòng chạy chức năng 1 trước.")
            continue
            
        tu_can_tim = input("Từ khóa cần tìm: ")
        tu_thay_the = input("Từ khóa thay thế: ")
        
        if tu_can_tim in mo_ta_video:
            mo_ta_video = mo_ta_video.replace(tu_can_tim, tu_thay_the)
            print("Thực hiện thay thế thành công dữ liệu mới -> Hiển thị mô tả mới sau khi tìm và thay thế thành công mã:")
            print(mo_ta_video)
        else:
            print("Không tìm thấy từ khóa cần tìm, hiển thị thông báo phù hợp")
            
    elif lua_chon == "5":
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ, mời nhập lại!")
