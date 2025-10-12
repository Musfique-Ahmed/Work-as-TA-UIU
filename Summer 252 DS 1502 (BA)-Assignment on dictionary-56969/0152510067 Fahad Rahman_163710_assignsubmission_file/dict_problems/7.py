book_shop = {
    'sci fi': 12,
    'mystery': 15,
    'horror': 8,
    'mythology': 10,
    'young_adult': 4,
    'adventure': 14
}

max_key = max(book_shop, key=book_shop.get)
print(f"The Highest Selling Book genre is {max_key} and the number of books sold are {book_shop[max_key]}")
