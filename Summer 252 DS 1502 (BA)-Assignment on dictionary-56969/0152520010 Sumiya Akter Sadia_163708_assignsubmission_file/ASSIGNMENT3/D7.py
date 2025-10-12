book_shop={
    "sci fi":12,
    "mystery":15,
    "horror":8,
    "mythology":10,
    "young_adult":4,
    "adventure":14
}
highest_book=""
highest_selling=0
for key,value in book_shop.items():
    if value>highest_selling:
        highest_book=key
        highest_selling=value
print(f'The Highest Selling Book genre is {highest_book} and the number of books sold are {highest_selling}')       