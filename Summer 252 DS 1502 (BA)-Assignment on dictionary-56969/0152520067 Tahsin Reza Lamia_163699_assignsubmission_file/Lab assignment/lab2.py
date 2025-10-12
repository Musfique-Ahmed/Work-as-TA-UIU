value={
    'x': 500, 'y': 5874, 'z': 560
}
def i (data):
    max_val = max(data.values())  
    min_val = min(data.values())
    print("Maximum Value:", max_val)
    print("Minimum Value:", min_val)
print(i(value))
