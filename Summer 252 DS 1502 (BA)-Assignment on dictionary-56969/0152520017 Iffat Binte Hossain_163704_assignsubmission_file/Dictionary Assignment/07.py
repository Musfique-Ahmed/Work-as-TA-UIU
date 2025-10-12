book_shop = {
    'sci fi': 12, 
    'mystery': 15, 
    'horror': 8,
    'mythology': 10, 
    'young_adult': 4, 
    'adventure':14
}

maxvalue = 0    
valuekey = None  
for key, value in book_shop.items():
    if value > maxvalue:
        maxvalue = value 
        valuekey = key    
print(f"The Highest Selling Book genre is {key} and the number of books sold are {maxvalue}")    
   