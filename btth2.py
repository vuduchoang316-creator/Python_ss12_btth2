# Phân tích 
# input :
# - Nhập mã sổ tiết kiệm:
# - Nhập tên khách hàng:
# - Nhập số tiền gửi:
# - Nhập kỳ hạn gửi theo tháng:
# - Nhập lãi suất năm:

# output:
    # danh sách tiết kiện  , thôgn báo,   tiền lãi dự kiện , menu hệ thống 

# Các thực hiện : 
# sử dụng vòng lặp để thực hiện chức năng menu , sử dụng f string để thiết lập bảng , sử dụng logic câu điều kiện để thực hiện phá bẫy chức năng .

# Luồng thực hiện :
# Case 1  hiển thị dánh sách sổ tiết kiệm , dùng vòng lặp for duyệt qua từng dict và sau đó in ra thành dạng bảng 
# case 2  cho người dùng nhập vào các trường dữ liệu , thiết lập điều kiện if else để vá bẫy dữ liệu , nếu như người dụng nhập dữ liệu lỗi -> báo lỗi , nếu nhập đúng : thông chấp nhận và thêm vào list 
# Case 3 yêu cầu người dùng nhập cácc trường dữ liệu : 
# - Nhập mã sổ tiết kiệm cần cập nhật:
# - Nhập tên khách hàng mới:
# - Nhập số tiền gửi mới:
# - Nhập kỳ hạn mới theo tháng:
# - Nhập lãi suất năm mới:
# chuẩn hóa dữ liệu đầu vào rồi kiểm tra , nếu mã không tồn tại báo lỗi và thoát chương trình hoặc cho nhập lại , nếu đúng yueeu cầu nhập các trường thông tin còn lại vào cũng kiểm tra dữ liệu nhập nếu như đúng mới cho phép cập nhật , và hiện thông báo thành công.
# case 4: Nhập mã sổ cần xóa và chuẩn hóa , kiểm tra tồn tại , nếu có thì cập nhật sổ thành closed , nếu không thì báo lỗi và cho nhập lại .
# case 5 nhập mã sổ , chuẩn hóa dữ liệu, kiểm tra sự tồn tại của sổ nếu khồn thaays báo và thoát chương trình , nếu có thực hiện duyệt qua các phần tử , tìm kiếm trạng thái avtive , nếu tìm thấy thì hiển thị số tiền lãi mà ng này nhận đc nếu không thì báo lỗi và thoát .
# case 6:
# Nhập vào mã sổ cần thực hiện rút trước hạn chuẩn hóa dữ liệu , duyệt và tìm kiếm , nếu như sổ không tồn tại , báo lỗi , nếu như tồn tại , thực hiện kiểm tra đến trạng thái sổ , nếu như status = "active" thì thực hiện tiếp theo  , nếu không thì báo lỗi ,  nhập số tháng , kiểm tra xem nếu âm sẽ báo lỗi và sau kì hạn cũng báo lỗi, nếu trước hạn tính theo 0.5% nếu đúng hạn thì tính theo đúng lãi ban đầu.  ,
# case 7: thoát 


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
    print("""
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình
""")
    choice = input("Lựa chọn chức năng (1-7): ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue
    choice = int(choice)
    match choice:
        case 1:
            if saving_accounts == []:
                print("Danh sách hiện đang chống")
                continue
            print("Danh sách số tiền tiết kiệm: ")
            for i , value in enumerate(saving_accounts):
                print(f"{i + 1}. Mã sổ: {value.get('account_id'):< 5} | Khách hàng: {value.get('customer_name)') :<15} | Số tiền gửi: {value.get('balance') :<15} | Kỳ hạn: {value.get('term_months') :<12} | Lãi xuất: {value.get('interest_rate') :<5}%/năm | Trạng thái: {value.get('status') :<8} ")
        case 2:
            while True:
                input_accout_id = input("Nhập mã sổ: ").strip().upper()
                check_id = False 
                for i , value in enumerate(saving_accounts):
                    if value.get('account_id') == input_accout_id:
                        check_id = True
                        break
                if check_id:
                    print("Mã sổ đã tổn tại")
                    continue
                break
            while True:
                input_customer = input("Nhập tên khách hàng: ").strip().title()
                if not input_customer:
                    print("Tên khách hàng không được để trống!")
                    continue
                break
            while True:
                input_balance = input("Nhập số tiền gửi: ")
                if not input_balance.isdigit():
                    print("Lỗi sổ tiền nhập vào không hợp lệ , vui lòng nhập lại")
                    continue
                input_balance = int(input_balance)
                if input_balance < 0:
                    print("Lỗi giá tiền không đc âm ")
                    continue
                break
            while True:
                input_term_month = input("Nhập vào số tháng kì hạn: ")
                if not input_term_month.isdigit():
                    print("Lỗi , số tháng nhập vào không hợp lệ. ")
                    continue
                input_term_month = int(input_term_month)
                if input_term_month < 0:
                    print("Lỗi tháng nhập vào < 0 ")
                    continue
                break
            while True:
                try:
                    input_interest_rate = float(input("Nhập lãi suất năm mới: "))
                    if input_interest_rate < 0:
                        print("[Lỗi]: Lãi suất không được âm")
                        continue
                    break
                except ValueError:
                    print("[Lỗi]: Lãi suất không hợp lệ")
            new_status = 'active'
            saving_accounts.append({
                "account_id": input_accout_id,
                "customer_name": input_customer,
                "balance": input_balance,
                "term_months": input_term_month,
                "interest_rate": input_interest_rate,
                "status": new_status
            })
        case 3:
            while True:
                input_accout_id = input("Nhập mã sổ tiết kiệnm: ")
                check_id = False
                for i,value in enumerate(saving_accounts):
                    if value.get('account_id') == input_accout_id:
                        check_id = True
                        break
                if check_id:
                    if value.get('status') == "active":
                        while True:
                            input_customer = input("Nhập tên khách hàng mới: ").strip().title()
                            if not input_customer:
                                print("[Lỗi]: Tên khách hàng không được để trống")
                                continue
                            break
                        while True:
                            input_balance = input("Nhập số tiền gửi mới: ")
                            if not input_balance.isdigit():
                                print("Số tiền không hợp lệ , vui lòng nhập lại.")
                                continue
                            input_balance = int(input_balance)
                            if input_balance < 0: 
                                print("[Lỗi]: Số tiền không được âm")
                                continue
                            break
                        while True:
                            input_term_month = input("Nhập kì hạn cần gửi: ")
                            if not input_term_month.isdigit():
                                print("[Lỗi]:Tháng nhập vào không hợp lệ.")
                                continue
                            input_term_month = int(input_term_month)
                            if input_term_month < 0:
                                print("[Lỗi]: Kỳ hạn theo tháng không được âm")
                                continue
                            break
                        while True:
                            try:
                                input_interest_rate = float(input("Nhập lãi suất năm mới: "))
                                if input_interest_rate < 0:
                                    print("[Lỗi]: Lãi suất không được âm")
                                    continue
                                break
                            except ValueError:
                                print("[Lỗi]: Lãi suất không hợp lệ")
                        saving_accounts[i]= {
                            "account_id": input_accout_id,
                            "customer_name": input_customer,
                            "balance": input_balance,
                            "term_months": input_term_month,
                            "interest_rate": input_interest_rate,
                            "status": "active"
                        }
                        break
                    else:
                        print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                        continue
                else:
                    print("Không tìm thấy mã sổ tiết kiệm!")
                    continue
        case 4:
            while True:
                check_id = False
                input_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
                if not input_id:
                    print("[Lỗi]:mã sản phẩm không được để trống")
                    continue
                for i , value in enumerate(saving_accounts):
                    if value.get('accaccount_id') == input_id:
                        check_id = True 
                        saving_accounts[i]['status'] = "closed"
                        break
                if check_id:
                    print("Tất toán thành công")
                    break
                else:
                    print("Không tìm thấy mã sổ tiết kiện")
                    continue
        case 5:
            while True:
                check_id = False
                input_accout_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
                if not input_accout_id:
                    print("Mã sổ không hợp lệ vui lòng nhập lại")
                    continue
                for i,value in enumerate(saving_accounts):
                    if value.get('account_id') == input_accout_id:
                        check_id = True
                        break
                if check_id:
                    if saving_accounts[i]['status'] == "active":
                        interest = saving_accounts[i]['balance'] * saving_accounts[i]['interest_rate']/100*saving_accounts[i]['term_months']/12
                        total_money = interest + saving_accounts[i]['balance']
                        print(f"Số tiền lãi là: {interest}")
                        print(f"Số tiền tổng là: {total_money}")
                        break
                    else:
                        print("Sổ tiết kiệm đã tất toán, không thể tính lãi")
                        continue
                else:
                    print("Không tìm thấy sản sổ tiết kiệm.")
                    continue
        case 6:
            while True:
                check_id = False
                input_accout_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
                if not input_accout_id:
                    print("Mã sổ không hợp lệ vui lòng nhập lại")
                    continue        
                for i,value in enumerate(saving_accounts):
                    if value.get('account_id') == input_accout_id:
                        check_id = True
                        break
                if check_id:
                    if saving_accounts[i]['status'] == 'active':
                        input_term_month = input("Nhập số tháng thực gửi: ")
                        if not input_term_month.isdigit():
                            print("[Lỗi] Số tháng gửi không hợp lệ")
                            continue
                        input_term_month = int(input_term_month)
                        if input_term_month < 0 or input_term_month > saving_accounts[i]['term_months']:
                            print("[Lỗi] Số tháng gửi thực không được âm và không được lớn hơn tháng gửi theo kì hạn")
                            continue
                        if input_term_month < saving_accounts[i]['term_months']:
                            interest = saving_accounts[i]['balance']*0.5 / 100 * input_term_month / 12
                        elif input_term_month == saving_accounts[i]['term_months']:
                            interest = saving_accounts[i]['balance'] * saving_accounts[i]['interest_rate'] / 100 * saving_accounts[i]['term_months'] / 12
                        total = saving_accounts[i]['balance'] + interest
                        print(f"Số tiền lãi nhận được: {interest}")
                        print(f"Tổng số tiền nhận được: {total}")
                        break
                    else:
                        print("Sổ tiết kiệm đã tất toán, không thể tính lãi")
                        continue
                else:
                    print("Không tìm thấy sổ tiết kiệm")
                    continue
        case 7:
            print("Thoát chương trình")
            break
        

