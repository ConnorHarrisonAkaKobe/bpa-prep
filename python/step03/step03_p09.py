order_total = float(input("Order total: "))
gift_wrap = input("Gift wrap? (y/n): ")

if order_total >= 50 and gift_wrap == "y":
    print(f"Final total: ${order_total + 3.00}")
elif order_total >= 50 and gift_wrap == "n":
    print(f"Final total: ${order_total}")
elif order_total <= 50 and gift_wrap == "y":
    print(f"Final total: ${order_total + 3.00 + 5.99}")
elif order_total <= 50 and gift_wrap == "n":
    print(f"Final total: ${order_total + 5.99}")
