product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 259000,
        "quantity": 15,
        "sold": 5
    },

    {
        "product_id": "SP002",
        "product_name": "Túi xách nữ",
        "price": 320000,
        "quantity": 8,
        "sold": 2
    },

    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG BÁN HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")

            for i, product in enumerate(product_list, start=1):

                status = ""

                if product["quantity"] <= 5:
                    status = "Sắp hết hàng"

                if product["quantity"] == 0:
                    status = "Hết hàng"

                print(
                    f"{i}. MS: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Trạng thái: {status}"
                )

    elif choice == "2":
        sell_id = input("Nhập mã sản phẩm muốn bán: ")
        sell_quantity = int(input("Nhập số lượng khách mua: "))

        found = False

        for product in product_list:
            if product["product_id"] == sell_id:
                found = True

                if sell_quantity <= 0:
                    print("Số lượng mua không hợp lệ")

                elif sell_quantity > product["quantity"]:
                    print("Số lượng tồn kho không đủ")

                else:
                    product["quantity"] -= sell_quantity
                    product["sold"] += sell_quantity

                    print("Bán sản phẩm thành công")

                break

        if not found:
            print("Mã sản phẩm không tồn tại")

    elif choice == "3":
        import_id = input("Nhập mã sản phẩm cần nhập thêm: ")
        import_quantity = int(input("Nhập số lượng nhập thêm: "))

        found = False

        for product in product_list:
            if product["product_id"] == import_id:
                found = True

                if import_quantity <= 0:
                    print("Số lượng nhập thêm không hợp lệ")

                else:
                    product["quantity"] += import_quantity
                    print("Nhập thêm hàng thành công")

                break

        if not found:
            print("Mã sản phẩm không tồn tại")

    elif choice == "4":

        if len(product_list) == 0:
            print("Chưa có doanh thu phát sinh")

        else:
            print("\n===== BÁO CÁO DOANH THU =====")

            total_revenue = 0

            for i, product in enumerate(product_list, start=1):

                revenue = product["price"] * product["sold"]

                total_revenue += revenue

                print(
                    f"{i}. {product['product_name']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Doanh thu: {revenue}"
                )

            print(f"\nTổng doanh thu: {total_revenue}")

            max_sold_product = max(product_list, key=lambda x: x["sold"])

            print(
                f"Sản phẩm bán chạy nhất: "
                f"{max_sold_product['product_name']}"
            )

    elif choice == "5":
        print("Thoát chương trình, cảm ơn bạn đã sử dụng.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")