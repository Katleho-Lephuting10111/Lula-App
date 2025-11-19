print('🎯 PERFUME BUSINESS ANALYZER')
print('=' * 40)

# Sample perfume data
products = [
    {'brand': 'Chanel', 'price': 125.99, 'sold': 156, 'type': 'EDP'},
    {'brand': 'Dior', 'price': 98.50, 'sold': 203, 'type': 'EDT'},
    {'brand': 'Gucci', 'price': 87.25, 'sold': 89, 'type': 'EDP'},
    {'brand': 'Versace', 'price': 76.99, 'sold': 134, 'type': 'EDT'}
]

# Business calculations
total_products = len(products)
total_sold = sum(p['sold'] for p in products)
total_revenue = sum(p['price'] * p['sold'] for p in products)
avg_price = sum(p['price'] for p in products) / total_products

print(f'📦 Total Products: {total_products}')
print(f'💰 Total Revenue: \')
print(f'🏷️  Average Price: \')
print(f'�� Units Sold: {total_sold}')

print('\n🏆 TOP SELLING BRANDS:')
print('-' * 25)

for product in products:
    revenue = product['price'] * product['sold']
    print(f'{product[\"brand\"]}: \ - {product[\"sold\"]} sold = \')

print('=' * 40)
print('✅ ANALYSIS COMPLETE!')
input('Press Enter to exit...')
