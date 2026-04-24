# file: test.py

def tambah(a, b):
    return a + b

for i in range(5):
    print(f"{i} + {i} = {tambah(i, i)}")
