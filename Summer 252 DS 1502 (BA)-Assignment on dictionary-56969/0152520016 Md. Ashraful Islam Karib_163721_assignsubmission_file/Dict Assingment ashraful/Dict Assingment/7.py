book_shop = {'sci fi': 12, 'mystery': 15, 'horror': 8,
'mythology': 10, 'young_adult': 4, 'adventure':14}
maxi=0
for key,value in book_shop.items():
    if value>maxi:
        maxi=value
        sobche_besi_book=key
print(f"The Highest Selling Book genre is {sobche_besi_book} and the number of books sold are {maxi}")