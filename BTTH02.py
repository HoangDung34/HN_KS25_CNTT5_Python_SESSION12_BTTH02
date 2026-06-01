saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    try:
        choice = int(input("""
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình
Nhập lựa chọn:
"""))
    except:
        print("Vui lòng nhập đúng định dạng số !!!")
        continue

    match choice:
        case 1:
            if len(saving_accounts) == 0:
                print("Danh sách sổ tiết kiệm hiện đang trống")
            else:
                print("Danh sách sổ tiết kiệm:")
                for index, acc in enumerate(saving_accounts, start=1):
                    print(f"{index}. Mã sổ: {acc["account_id"]} | Khách hàng: {acc["customer_name"]} | Số tiền gửi: {acc["balance"]} | Kỳ hạn: {acc["term_months"]} tháng | Lãi xuất: {acc["interest_rate"]} %/năm | Trạng thái: {acc["status"]}")
        case 2:
            while True:
                acc_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
                check = False

                for acc in saving_accounts:
                    if acc["account_id"] == acc_id:
                        check = True
                        break

                if check:
                    print("Mã sổ tiết kiệm đã tồn tại!")
                    continue 
                else:
                    break

            while True:
                name_customer = input("Nhập tên khách hàng: ").strip().title()

                if name_customer == "":
                    print("Tên khách hàng không được để trống")
                    continue
                else:
                    break
            
            while True:
                price = int(input("Nhập số tiền gửi: "))

                if price < 0:
                    print("Số tiền gửi phải là số nguyên dương")
                    continue
                else:
                    break

            while True:
                term = int(input("Nhập kỳ hạn gửi theo tháng: "))

                if term < 0:
                    print("Kỳ hạn gửi phải là số nguyên dương")
                    continue
                else:
                    break

            while True: 
                interest_rate =  int(input("Nhập lãi suất năm: "))

                if interest_rate <= 0:
                    print("Lãi suất năm phải là số thực lớn hơn 0")
                    continue
                else:
                    break

            saving_accounts.append({"account_id": acc_id, "customer_name": name_customer, "balance": price, "term_months": term, "interest_rate": interest_rate, "status": "active"})
        case 3:
            search_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            check = False

            for acc in saving_accounts:
                if acc["account_id"] == search_id:
                    check = True

                    if acc["status"] == "active":
                        while True:
                            new_name = input("Nhập tên khách hàng mới: ").strip().title()
                            if new_name == "":
                                print("Tên khách hàng mới không được để trống")
                                continue                                    
                            else:
                                break

                        while True:
                            new_price = int(input("Nhập số tiền gửi mới: "))

                            if new_price < 0:
                                print("Số tiền gửi mới phải là số nguyên dương")
                                continue
                            else:
                                break

                        while True:
                            new_term = int(input("Nhập kỳ hạn mới theo tháng: "))

                            if new_term < 0:
                                print("Kỳ hạn mới phải là số nguyên dương")
                                continue
                            else:
                                break
                        
                        while True:
                            new_interest_rate = int(input("Nhập lãi suất năm: "))

                            if new_interest_rate <= 0:
                                print("Lãi suất năm mới phải là số thực lớn hơn 0")
                                continue
                            else:
                                break

                        acc["customer_name"] = new_name
                        acc["balance"] = new_price
                        acc["term_months"] = new_term
                        acc["interest_rate"] = new_interest_rate     

                        print("Cập nhật thành công")
            if not check:
                print("Không tìm thấy mã sổ tiết kiệm!")
        case 4:
            search_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
            check = True

            for acc in saving_accounts:
                if search_id == acc["account_id"]:
                    check = True
                    acc["status"] = "closed"
            
            if check:
                print("Tất toán sổ tiết kiệm thành công!")
            else:
                print("Không tìm thấy mã sổ tiết kiệm")
        case 5:
            search_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            check = False
            interest = 0
            total_money = 0

            for acc in saving_accounts:
                if search_id == acc["account_id"]:
                    check = True

                    if acc["status"] == "active":
                        interest = acc["balance"] * acc["interest_rate"]/100 * acc["term_months"]/12
                        total_money = interest + acc["balance"]
            
            if check:
                print(f"Số tiền lãi nhận được khi gửi đủ kỳ hạn: {interest}")
                print(f"Tổng tiền nhận khi đến hạn: {total_money}")
            else:
                print("Không tìm thấy mã sổ tiết kiệm!")
        case 6:
            search_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            check = False
            interest = 0
            total_money = 0

            for acc in saving_accounts:
                if search_id == acc["account_id"]:
                    check = True

                    if  acc["status"] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                    else:
                        while True:
                            term_month = int(input("Nhập số tháng thực gửi: "))

                            if term_month < 0:
                                print("Số tháng thực gửi phải là số nguyên dương")
                                continue
                            else:
                                break
                        
                        if term_month < acc["term_months"]:
                            interest_rate = 0.5
                        else:
                            interest_rate = acc["interest_rate"]

                        interest = acc["balance"] * interest_rate/100 * acc["term_months"]/12
                        total_money = acc["balance"] + interest 
            if check:
                print(f"Tiền lãi thực nhận: {interest}")
                print(f"Tổng tiền thực nhận: {total_money}")
            else:
                print("Không tìm thấy mã sổ tiết kiệm!")            
        case 7:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng chọn chức năng từ 1 đến 7 !!!")