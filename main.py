rawInput = input("Nhập vào tên ; năm sinh: ")

while True:
    if len(rawInput)!=0:
        print("===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
        print("1. Hiển thị chuỗi dữ liệu gốc")
        print("2. Chuẩn hóa Họ tên và tính Tuổi")
        print("3. Tạo Mã ID và Email tự động")
        print("4. Thoát chương trình")
        print("=====================================")
        choice = int(input("Nhập lựa chọn của bạn (1-4): "))
        match choice:
            case 1:
                print(f"Chuỗi gốc: {rawInput}")
            case 2:
                print(f"Họ và tên: {rawInput.strip().split(";")[0].lower().title()}")
                print(f"Tuổi: {2026 - int(rawInput.strip().split(";")[1])}")
            case 3:
                email=""
                name = rawInput.strip().split(";")
                userID = name[0].strip().split(" ")[-1].upper() + name[1].strip()[-2:]
                listLetter=name[0].strip().split(" ")
                for letter in listLetter:
                    email+=letter[0]
                email+="@company.com"
                print(f"Họ và tên: {name[0].title()}")
                print(f"Mã ID    : {userID}")
                print(f"Email    : {email}")
            case 4:
                break
            case _:
                print("Lựa chọn không hợp lệ")
    else:
        print("Không có dữ liệu để thao tác")
        break