import json
from collections import Counter
with open('orders_july_2023.json', 'r', encoding='utf-8') as file:
    orders = json.load(file)
    max_price = 0
    max_order = ''
    for order_num, order_data in orders.items():
        if order_data['price'] > max_price:
            max_price = order_data['price']
            max_order = order_num
    print(f'1️⃣ Самый дорогой заказ: {max_order}, сумма: {max_price}')
    max_quantity = 0
    max_q_order = ''
    for order_num, order_data in orders.items():
        if order_data['quantity'] > max_quantity:
            max_quantity = order_data['quantity']
            max_q_order = order_num
    print(f'2️⃣ Заказ с наибольшим количеством товаров: {max_q_order}, товаров: {max_quantity}')
    dates = [order_data['date'] for order_data in orders.values()]
    most_common_date = Counter(dates).most_common(1)[0]
    print(f'3️⃣ День с наибольшим количеством заказов: {most_common_date[0]}, заказов: {most_common_date[1]}')
    users = [order_data['user_id'] for order_data in orders.values()]
    most_orders_user = Counter(users).most_common(1)[0]
    print(f'4️⃣ Пользователь с наибольшим количеством заказов: {most_orders_user[0]}, заказов: {most_orders_user[1]}')
    user_total = {}
    for order_data in orders.values():
        user = order_data['user_id']
        price = order_data['price']
        user_total[user] = user_total.get(user, 0) + price
    max_user = max(user_total, key=user_total.get)
    print(f'5️⃣ Пользователь с наибольшей суммой заказов: {max_user}, сумма: {user_total[max_user]}')
    total_price = sum(order['price'] for order in orders.values())
    avg_price = total_price / len(orders)
    print(f'6️⃣ Средняя стоимость заказа: {avg_price:.2f}')
    total_quantity = sum(order['quantity'] for order in orders.values())
    avg_item_price = total_price / total_quantity
    print(f'7️⃣ Средняя стоимость товаров: {avg_item_price:.2f}')
















