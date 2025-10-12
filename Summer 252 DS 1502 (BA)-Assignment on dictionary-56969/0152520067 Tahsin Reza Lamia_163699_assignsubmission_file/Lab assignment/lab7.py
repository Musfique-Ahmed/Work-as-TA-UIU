book_shop = {
    'sci fi': 12,
    'mystery': 15,
    'horror': 8,
    'mythology': 10, 
    'young_adult': 4, 
    'adventure':14
}
highest_genre = max(book_shop, key= book_shop.get)
highest_value = book_shop[highest_genre]
print("The Highest Selling Book genre is", highest_genre,"and the number of books sold are",highest_value)
