transaction_list = [
    {
        "tx_id": "TX001",
        "content": "Thu tien ban hang thang 5",
        "type": "Thu",
        "base_amount": 25000000,
        "tax_rate": 10,
        "actual_amount": 27500000,
        "scale": "Lớn"
    },
    {
        "tx_id": "TX002",
        "content": "Chi tien mat bang",
        "type": "Chi",
        "base_amount": 12000000,
        "tax_rate": 0,
        "actual_amount": 12000000,
        "scale": "Lớn"
    }
]

def case1():
    if len(transaction_list) == 0:
        print("Danh sách giao dịch đang trống!")
        return

    print("-" * 120)
    print(f"{'Mã TX':<10}{'Nội dung':<30}{'Loại':<10}{'Tiền gốc':<15}{'Thuế':<10}{'Thực tế':<18}{'Quy mô'}")
    print("-" * 120)

    for tx in transaction_list:
        print(
            f"{tx['tx_id']:<10}"
            f"{tx['content']:<30}"
            f"{tx['type']:<10}"
            f"{tx['base_amount']:<15,.0f}"
            f"{str(tx['tax_rate'])+'%':<10}"
            f"{tx['actual_amount']:<18,.0f}"
            f"{tx['scale']}"
        )

while True:
    print("\n Hiển thị nhật kí giao dịch")
    print("Ghi nhận giao dịch")
    print("Cập nhật chứng từ giao dịch")
    print("Xoa giao dịch lỗi")
    print("Tìm kiếm giao dịch")
    print("Thống kê tổng dòng tiền")
    print("Phân loại quy mô tự động")
    print("Thoát")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        case1()

    elif choice == "2":
        case2()

    elif choice == "8":
        print("Cảm ơn đã sử dụng chường!Gòi Cúc")
        
    else:
        print("chọn cái gì vậy má!!")
