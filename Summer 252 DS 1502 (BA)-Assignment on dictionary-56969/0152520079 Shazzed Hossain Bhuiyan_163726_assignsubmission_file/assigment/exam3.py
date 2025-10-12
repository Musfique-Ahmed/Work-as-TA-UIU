def check_key(d,k):
    if k in d:
        return True
    else:
        return False
    
x = {'iron man':'tony starck','hulk':'bruce banner'}
print(check_key(x,'hulk'))
print(check_key(x,'batman'))