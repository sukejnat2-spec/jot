import tomllib

with open('shop_config.toml', 'rb') as f:
    config = tomllib.load(f)

print(f'Добро пожаловать в {config['shop']['name']}! Цены указаны в {config['shop']['currency']}')
print(f'Налог: {config['shop']['tax_rate']}')
print(f'Бесплатная доставка при заказе от {config["delivery"]["free_delivery_threshold"]} {config['shop']['currency']}')

def calculate_total(price, tax_rate):
    return price + (price  * tax_rate / 100)
