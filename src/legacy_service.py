
orders = []
refunds = []
discounts = {"VIP": 0.20, "STUDENT": 0.10, "NONE": 0}


def process_order(order_id, customer, items, discount="NONE", history=[]):
    print("Starting order processing...")

    if order_id <= 0:
        print("Invalid order ID")
        return False

    if customer == "":
        print("Customer name is empty")
        return False

    if len(items) == 0:
        print("Order has no items")
        return False

    total = 0

    for item in items:
        if item["price"] <= 0:
            print("Invalid item price")
            return False

        if item["quantity"] <= 0:
            print("Invalid quantity")
            return False

        total = total + item["price"] * item["quantity"]

    if discount == "VIP":
        total = total - total * 0.20
    elif discount == "STUDENT":
        total = total - total * 0.10
    elif discount == "NONE":
        total = total
    elif discount == "SPECIAL":
        total = total - total * 0.15
    else:
        print("Unknown discount")
        return False

    if total > 1000:
        total = total - 50

    if total > 500:
        shipping = 0
    elif total > 200:
        shipping = 10
    elif total > 100:
        shipping = 20
    else:
        shipping = 30

    total = total + shipping

    if total < 0:
        print("Invalid total")
        return False

    order = {
        "id": order_id,
        "customer": customer,
        "items": items,
        "total": total,
        "status": "NEW",
        "discount": discount
    }

    orders.append(order)
    history.append(order_id)

    try:
        file = open("orders.txt", "a")
        file.write(str(order) + "\n")
        file.close()
    except:
        print("Could not save order")

    print("Order created successfully")
    print("Customer:", customer)
    print("Total:", total)
    print("Shipping:", shipping)

    return True


def cancel_order(order_id):
    for order in orders:
        if order["id"] == order_id:
            if order["status"] == "NEW":
                order["status"] = "CANCELLED"
                print("Order cancelled")
                return True
            elif order["status"] == "PAID":
                order["status"] = "REFUND_PENDING"
                print("Refund required")
                return True
            elif order["status"] == "SHIPPED":
                print("Cannot cancel shipped order")
                return False
            elif order["status"] == "DELIVERED":
                print("Use refund request")
                return False
            else:
                print("Unknown order status")
                return False

    print("Order not found")
    return False


def pay_order(order_id):
    for order in orders:
        if order["id"] == order_id:
            if order["status"] == "NEW":
                order["status"] = "PAID"
                print("Payment successful")
                return True
            else:
                print("Order cannot be paid")
                return False

    print("Order not found")
    return False


def create_refund(order_id, reason, amount):
    for order in orders:
        if order["id"] == order_id:
            if order["status"] == "PAID" or order["status"] == "DELIVERED":
                if amount > 0 and amount <= order["total"]:
                    if len(reason) >= 10:
                        refund = {
                            "order_id": order_id,
                            "reason": reason,
                            "amount": amount,
                            "status": "PENDING"
                        }
                        refunds.append(refund)
                        order["status"] = "REFUND_PENDING"
                        print("Refund created")
                        return True
                    else:
                        print("Reason is too short")
                        return False
                else:
                    print("Invalid refund amount")
                    return False
            else:
                print("Refund is not available")
                return False

    print("Order not found")
    return False


def show_orders():
    print("ALL ORDERS")
    for order in orders:
        print(order)


def main():
    print("ORDER PROCESSOR")
    print("1. Create order")
    print("2. Show orders")
    print("3. Pay order")
    print("4. Cancel order")
    print("5. Create refund")

    choice = input("Choose action: ")

    if choice == "1":
        order_id = int(input("Order ID: "))
        customer = input("Customer: ")
        price = float(input("Price: "))
        quantity = int(input("Quantity: "))
        discount = input("Discount (VIP/STUDENT/NONE): ")

        items = [{"price": price, "quantity": quantity}]

        process_order(order_id, customer, items, discount)

    elif choice == "2":
        show_orders()

    elif choice == "3":
        order_id = int(input("Order ID: "))
        pay_order(order_id)

    elif choice == "4":
        order_id = int(input("Order ID: "))
        cancel_order(order_id)

    elif choice == "5":
        order_id = int(input("Order ID: "))
        reason = input("Refund reason: ")
        amount = float(input("Refund amount: "))
        create_refund(order_id, reason, amount)

    else:
        print("Unknown action")


if __name__ == "__main__":
    main()
