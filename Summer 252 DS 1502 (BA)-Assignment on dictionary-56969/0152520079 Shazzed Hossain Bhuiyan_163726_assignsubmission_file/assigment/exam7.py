books = {'Alchemist': 12, 'Harry Potter': 18, 'Inferno': 15, 'Mystery': 20}

mx = max(books, key=books.get)
print("Highest Selling:", mx, "=", books[mx])