def original_price_total(balloons: int, cakes: int, streamers: int) -> int:
    return balloons * 4 + cakes * 12 + streamers * 6


def percent_to_decimal(number: int) -> float:
    return number / 100


def discount_amount(price: float, rate: float) -> float:
    return price * rate


def area(width: int, length: int) -> int:
    return width * length


if __name__ == "__main__":
    original_price = original_price_total(3, 2, 1)
    percent = percent_to_decimal(5)
    discount_price = discount_amount(original_price, percent)
    final_price = original_price - discount_price

    print(f"The total cost before coupon: ${original_price:.2f}")
    print(f"The total cost after applying the coupon of 5%: ${final_price:.2f}")

    print(f"The cost per guest if 8 people are attending: ${original_price / 8}")

    print(f"The photo area is {area(7, 7)}")

    cupcakes_quantity = 50
    pack_box_hold = 6
    print(f"The number of boxes fill is {cupcakes_quantity // pack_box_hold}")
    print(f"The number of cupcakes left over is {cupcakes_quantity % pack_box_hold}")
