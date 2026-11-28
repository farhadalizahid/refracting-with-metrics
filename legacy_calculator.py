"""
Legacy order calculator (intentionally messy: deeply nested conditions).
This is the "before" version used for the refactoring lab.
"""


def calculate_total(items, discount_code, customer_type, is_holiday):
    total = 0
    for item in items:
        category = item.get('category')
        if category == 'electronics':
            if customer_type == 'premium':
                if is_holiday:
                    total += item['price'] * 0.80
                else:
                    total += item['price'] * 0.85
            else:
                if is_holiday:
                    total += item['price'] * 0.85
                else:
                    total += item['price'] * 0.90
        elif category == 'clothing':
            if customer_type == 'premium':
                if is_holiday:
                    total += item['price'] * 0.75
                else:
                    total += item['price'] * 0.80
            else:
                if is_holiday:
                    total += item['price'] * 0.80
                else:
                    total += item['price'] * 0.85
        else:
            if customer_type == 'premium':
                if is_holiday:
                    total += item['price'] * 0.85
                else:
                    total += item['price'] * 0.90
            else:
                if is_holiday:
                    total += item['price'] * 0.90
                else:
                    total += item['price'] * 0.95

    if discount_code == 'VIP20':
        total = total * 0.8
    else:
        if discount_code == 'SUMMER':
            total = total * 0.9
        else:
            total = total
    return total


def process_order(order_data):
    if order_data:
        if 'items' in order_data:
            if len(order_data['items']) > 0:
                if 'customer' in order_data:
                    result = calculate_total(
                        order_data['items'],
                        order_data.get('discount_code'),
                        order_data['customer'].get('type'),
                        order_data.get('is_holiday', False),
                    )
                    return result
                else:
                    return None
            else:
                return 0
        else:
            return None
    else:
        return None


# Name used by test_performance.py
legacy_calc = calculate_total
