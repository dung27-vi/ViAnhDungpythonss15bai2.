""" 
Truyền dữ liệu qua Arguments: các hàm cần nhận dữ liệu do người dùng nhập hoặc dữ liệu phục vụ tính toán:

    deposit_money(amount) → nhận số tiền nạp.
    check_withdrawal_rules(amount) → nhận số tiền cần rút để kiểm tra điều kiện.
    execute_withdrawal(amount) → nhận số tiền cần rút để thực hiện giao dịch.

-> Việc truyền tham số giúp hàm linh hoạt và có thể tái sử dụng với nhiều giá trị khác nhau.

Thao tác trực tiếp với Global Variables: các hàm cần đọc hoặc cập nhật trạng thái chung của hệ thống:

    display_balances() → đọc user_account_balance và atm_vault_balance.
    deposit_money() → cập nhật user_account_balance và atm_vault_balance bằng từ khóa global.
    execute_withdrawal() → cập nhật user_account_balance và atm_vault_balance bằng từ khóa global.

 """
atm_vault_balance = 50000000
user_account_balance = 10000000


def display_balances():
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")


def deposit_money(amount):
    global user_account_balance
    global atm_vault_balance

    user_account_balance += amount
    atm_vault_balance += amount

    return True


def check_withdrawal_rules(amount):
    fee = 1100
    total_money = amount + fee

    if amount % 50000 != 0:
        return "INVALID_AMOUNT"

    if total_money > user_account_balance:
        return "INSUFFICIENT_FUNDS"

    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"

    return "OK"


def execute_withdrawal(amount):
    global user_account_balance
    global atm_vault_balance

    fee = 1100

    user_account_balance -= amount + fee
    atm_vault_balance -= amount

    print("Giao dịch đang xử lý...")
    print(f"Phí giao dịch: {fee:,} VND")
    print(f"Bạn đã rút thành công {amount:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")


def main():
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")

        choice = input("Vui lòng chọn giao dịch (1-4): ")

        if choice == "1":
            display_balances()

        elif choice == "2":
            print("\n--- NẠP TIỀN ---")

            amount = input("Nhập số tiền muốn nạp: ")

            if not amount.isdigit():
                print("Số tiền không hợp lệ.")
                continue

            amount = int(amount)

            if amount <= 0:
                print("Số tiền không hợp lệ.")
                continue

            deposit_money(amount)

            print(
                f"Giao dịch thành công! "
                f"Số dư tài khoản hiện tại: "
                f"{user_account_balance:,} VND."
            )

        elif choice == "3":
            print("\n--- RÚT TIỀN ---")

            amount = input("Nhập số tiền cần rút: ")

            if not amount.isdigit():
                print("Số tiền không hợp lệ.")
                continue

            amount = int(amount)

            if amount <= 0:
                print("Số tiền không hợp lệ.")
                continue

            result = check_withdrawal_rules(amount)

            if result == "INVALID_AMOUNT":
                print("Số tiền rút phải là bội số của 50,000")

            elif result == "INSUFFICIENT_FUNDS":
                print("Giao dịch thất bại: Tài khoản không đủ số dư.")

            elif result == "ATM_OUT_OF_CASH":
                print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")

            else:
                execute_withdrawal(amount)

        elif choice == "4":
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break

        else:
            print("Lựa chọn không hợp lệ.")


main()