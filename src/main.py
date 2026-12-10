from src.models.order import OrderItem
from src.services.order_service import OrderService
from src.storage.repository import OrderRepository


def main():
    repository = OrderRepository()
    service = OrderService(repository)

    while True:
        print("\nORDER PROCESSOR")
        print("1. Create order")
        print("2. Show orders")
        print("3. Pay order")
        print("4. Cancel order")
        print("5. Create refund")
        print("0. Exit")

        choice = input("Choose action: ")

        try:
            if choice == "1":
                order_id = int(input("Order ID: "))
                customer = input("Customer: ")
                price = float(input("Price: "))
                quantity = int(input("Quantity: "))
                discount = input("Discount (VIP/STUDENT/NONE/SPECIAL): ")

                items = [OrderItem(price, quantity)]
                order = service.create_order(order_id, customer, items, discount)
                print(f"Order created. Total: {order.total:.2f}")

            elif choice == "2":
                for order in service.get_orders():
                    print(order)

            elif choice == "3":
                order_id = int(input("Order ID: "))
                print(service.pay_order(order_id))

            elif choice == "4":
                order_id = int(input("Order ID: "))
                print(service.cancel_order(order_id))

            elif choice == "5":
                order_id = int(input("Order ID: "))
                reason = input("Refund reason: ")
                amount = float(input("Refund amount: "))
                print(service.create_refund(order_id, reason, amount))

            elif choice == "0":
                print("Goodbye!")
                break

            else:
                print("Unknown action")

        except (ValueError, TypeError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
