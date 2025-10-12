list = [
    {'item':'apple','ammount':10},
    {'item':'apple','ammount':20},
    {'item':'banana','ammount':30}
]
res = {}
for i in list:
    if i ['item']in res:
        res[i['item']] += i['ammount']
    else:
        res[i['item']] = i['ammount']
print(res)