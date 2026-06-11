import logging


DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}


class ItemNotFoundError(Exception):
    pass


class InvalidQuantityError(Exception):
    pass


def view_menu():
    """Hiển thị thực đơn."""

    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")

    for code, item in DRINK_MENU.items():
        print(
            f"[{code}] - {item['name']} - "
            f"{item['price']:,} VNĐ"
        )


def add_to_order(order):
    """Thêm món vào giỏ hàng."""

    print("\n--- THÊM MÓN VÀO GIỎ ---")

    try:
        drink_code = input(
            "Nhập mã đồ uống: "
        ).strip().upper()

        if drink_code not in DRINK_MENU:
            raise ItemNotFoundError

        quantity = int(
            input("Nhập số lượng: ")
        )

        if quantity <= 0:
            raise InvalidQuantityError

        order.append({
            "code": drink_code,
            "quantity": quantity
        })

        logging.info(
            f"Added {quantity} of "
            f"{drink_code} to order"
        )

        print(
            f"Đã thêm {quantity} x "
            f"{DRINK_MENU[drink_code]['name']} "
            f"vào giỏ hàng."
        )

    except ValueError:
        print(
            "Vui lòng nhập số lượng "
            "là một số nguyên!"
        )

        logging.error(
            "ValueError - Invalid quantity input"
        )

    except ItemNotFoundError:
        print(
            "Mã đồ uống không hợp lệ, "
            "vui lòng kiểm tra lại thực đơn!"
        )

        logging.warning(
            f"ItemNotFoundError - "
            f"Code: {drink_code}"
        )

    except InvalidQuantityError:
        print("Số lượng phải lớn hơn 0!")

        logging.warning(
            f"InvalidQuantityError - "
            f"Quantity: {quantity}"
        )


def calculate_total(order):
    """Tính tổng tiền."""

    total = 0

    for item in order:
        price = DRINK_MENU[
            item["code"]
        ]["price"]

        total += price * item["quantity"]

    return total


def view_order(order):
    """Xem giỏ hàng."""

    if not order:
        print(
            "Giỏ hàng trống, vui lòng "
            "chọn món (Chức năng 2)."
        )
        return

    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print(
        "Mã SP | Tên đồ uống | "
        "Đơn giá | Số lượng | Thành tiền"
    )

    for item in order:
        code = item["code"]
        quantity = item["quantity"]

        name = DRINK_MENU[code]["name"]
        price = DRINK_MENU[code]["price"]

        subtotal = price * quantity

        print(
            f"{code} | {name} | "
            f"{price:,} | "
            f"{quantity} | "
            f"{subtotal:,} VNĐ"
        )

    print("-" * 50)
    print(
        f"Tổng tiền cần thanh toán: "
        f"{calculate_total(order):,} VNĐ"
    )


def checkout(order):
    """Thanh toán."""

    if not order:
        print(
            "Giỏ hàng trống, vui lòng "
            "chọn món (Chức năng 2)."
        )
        return

    total = calculate_total(order)

    print("\n--- THANH TOÁN ---")
    print(
        f"Tổng tiền cần thanh toán: "
        f"{total:,} VNĐ"
    )

    confirm = input(
        f"Xác nhận thanh toán "
        f"{total:,} VNĐ? (y/n): "
    ).strip().lower()

    if confirm == "y":
        print("Thanh toán thành công.")

        logging.info(
            "Checkout successful"
        )

        order.clear()

        print(
            "Giỏ hàng đã được làm trống."
        )

    elif confirm == "n":
        print(
            "Đã hủy thao tác thanh toán. "
            "Quay lại menu chính."
        )

    else:
        print(
            "Lựa chọn không hợp lệ. "
            "Thanh toán đã bị hủy."
        )