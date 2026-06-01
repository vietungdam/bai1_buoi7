while True :
    print("hệ thống quản lý nọi dung tiktok")
    print("1. Nhập và phân tích thông tin video")
    print("2. chuân hóa tên tài khoản ")
    print("3. kiểm tra tính hợp lệ của hastag")
    print("4. tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. thoát!")
    
    choice = input("nhập lựa chọn của bạn: ")
    match choice :
        case "1":
            account_name = input("nhập vào tên tài khoản: ")
            title = input ("nhập vào tiêu đề")
            description = input("nhập vào mô tả:")
            list_hastag = input("nhập vào danh sách hsaatag: ")
            
            print(f"tên tài khoản : {account_name.strip()}")
            print(f"tiêu đề: {title.title().strip()}")
            print(f"mô tả: {description.strip()}")
            print(f"độ dài video: {len(description)}")
            count_space = description.count (" ")
            print(f"số lượng từ trong mô tả: {count_space +1}")
            temp_list = list_hastag.split(",")
            new = "".join(temp_list)
            print(f"danh sách hastag sau khi chuẩn hóa khoản trắng: {new.strip()} ")
            count_hastag = list_hastag.split(",")
            print(f"số lượng hastag : {len(count_hastag)}")
            print(f"mô tả chuyển thành chữ thường: {description.lower()}")
            print(f"mô tả chuyển thành chữ thường: {description.upper()}")
            print(f"tên tài khoản ban đầu : {account_name}")
            print(f"tên tài khoản đc chuẩn hóa: @{account_name.lower()}")
        case "2":
            print(f"tên tài khoản ban đầu : {account_name}")
            print(f"tên tài khoản đc chuẩn hóa: @{account_name.lower()}")
        case "3":
            new_hastag = input("nhập vào hastag mới: ")
            if (len(new_hastag) == 0 ):
                print("không được rổng")
            elif not new_hastag.startswitch('#'):
                print("phải bắt đầu bằng dấu thăng #")
            elif " " in new_hastag :
                print("không được chứa khoản trắng")
            elif len(new_hastag)< 2:
                print("ht không đc bé hơn 2 ký tụ")
            else: 
                print("hastag hợp lệ")
                list_hastag = list_hastag + new_hastag
                print(f"danh sach hastag mới{ list_hastag}")
        case "4":
            find_word = input("nhập vào từ khóa cần tìm : ")
            replace_word = input("nhập vào từ khóa thay thê: ")
            count_word =  description.count(find_word.upper())
            if(count_word > 0):
                description = description.replace(find_word, replace_word)
                print(f"mô tả sau khi thay thế : {description}")
            print(f"số lượng từ tìm đc là : {count_word}   ")             
        case "5":
            print("thoát")
            break
        case _:
            print("lựa chọn không hợp lệ")
            
            