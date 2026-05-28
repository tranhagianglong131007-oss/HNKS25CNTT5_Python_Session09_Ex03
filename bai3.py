"""  
input:
    menu lựa chọn
    mã đơn hàng
output:
    hiển thị danh sách đơn hàng
    thông báo thêm, xóa thành công
    thông báo lỗi
Đề xuất giải pháp:
    sử dụng vòng lặp while true 
"""
order_list = ["GE001", "GE002", "GE003"]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ")
    choice = int(choice)

    match choice:
        case 1:
            if order_list:
                print("\nDanh sách đơn hàng hiện tại:")
                for i, order in enumerate(order_list, start=1):
                    print(f"{i}. {order}")
            else:
                print("Danh sách đơn hàng hiện đang trống.")

        case 2:
            new_order = input("Nhập mã đơn hàng mới: ").strip().upper()
            order_list.append(new_order)
            print(f"Đã thêm đơn hàng: {new_order}")

        case 3:
            del_order = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
            if del_order in order_list:
                order_list.remove(del_order)
                print(f"Đã xóa đơn hàng: {del_order}")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")

        case 4:
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

