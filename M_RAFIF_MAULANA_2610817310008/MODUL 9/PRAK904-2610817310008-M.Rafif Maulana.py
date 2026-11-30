n = int(input())

stock = {}
for i in range(n):
    parts = input().split()
    stock[parts[0]] = int(parts[1])
for item, amount in stock.items():
    print(item, ":", amount)

search = input()
if search in stock:
    print("Stok", search, "saat ini :", stock[search])
else:
    print("Barang", search, "tidak ada di gudang")
