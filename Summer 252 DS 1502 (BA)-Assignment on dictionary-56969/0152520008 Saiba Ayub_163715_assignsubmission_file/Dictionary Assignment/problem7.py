book_shop = {
    'sci fi': 12, 
    'mystery': 15, 
    'horror': 8, 
    'mythology': 10, 
    'young_adult': 4, 
    'adventure':14
} 

max_sell = 0
max_category = ''
for k in book_shop:
    if book_shop.get(k) > max_sell:
        max_sell = book_shop.get(k)
        max_category = k

print(f'The Highest Selling Book genre is {max_category} and the number of books sold are {max_sell}')