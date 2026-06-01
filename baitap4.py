order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    main_choice = input("Nhập lựa chọn: ")

    match main_choice:
        case "1":
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("\nDanh sách đơn hàng hiện tại:")
                for index, order in enumerate(order_list, start=1):
                    print(f"{index}. {order}")

        case "2":
            while True:
                print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
                print("1. Thêm đơn hàng mới")
                print("2. Sửa đơn hàng theo vị trí")
                print("3. Xóa đơn hàng theo vị trí")
                print("4. Quay lại menu chính")

                sub_choice = input("Nhập lựa chọn: ")

                match sub_choice:
                    case "1":
                        order_code = input(
                            "Nhập mã đơn hàng: "
                        ).upper()

                        order_status = input(
                            "Nhập trạng thái đơn hàng: "
                        ).upper()

                        new_order = (
                            f"{order_code} - {order_status}"
                        )

                        order_list.append(new_order)

                        print("Thêm đơn hàng thành công!")

                    case "2":
                        position = input(
                            "Nhập vị trí cần sửa: "
                        )

                        if not position.isdigit():
                            print("Vị trí không hợp lệ!")
                            continue

                        position = int(position)

                        if position < 1 or position > len(order_list):
                            print("Không tồn tại đơn hàng ở vị trí này!")
                            continue

                        order_code = input(
                            "Nhập mã đơn hàng mới: "
                        ).upper()

                        order_status = input(
                            "Nhập trạng thái mới: "
                        ).upper()

                        order_list[position - 1] = (
                            f"{order_code} - {order_status}"
                        )

                        print("Cập nhật đơn hàng thành công!")

                    case "3":
                        position = input(
                            "Nhập vị trí cần xóa: "
                        )

                        if not position.isdigit():
                            print("Vị trí không hợp lệ!")
                            continue

                        position = int(position)

                        if position < 1 or position > len(order_list):
                            print("Không tồn tại đơn hàng ở vị trí này!")
                            continue

                        deleted_order = order_list.pop(position - 1)

                        print(
                            f"Đã xóa đơn hàng: {deleted_order}"
                        )

                    case "4":
                        break

                    case _:
                        print(
                            "Lựa chọn không hợp lệ, vui lòng nhập lại!"
                        )

        case "3":

            pending = 0
            delivering = 0
            completed = 0
            cancelled = 0

            for order in order_list:

                status = order.split(" - ")[1]

                match status:
                    case "PENDING":
                        pending += 1

                    case "DELIVERING":
                        delivering += 1

                    case "COMPLETED":
                        completed += 1

                    case "CANCELLED":
                        cancelled += 1

            print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
            print(f"PENDING: {pending}")
            print(f"DELIVERING: {delivering}")
            print(f"COMPLETED: {completed}")
            print(f"CANCELLED: {cancelled}")
            print(f"Tổng số đơn hàng: {len(order_list)}")

        case "4":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")