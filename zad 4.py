def ne_paran():
    for i in range(n):
        if i % 2 == 0:
            yield i "paran"
        else:
            yield i "neparan"

for tekst in ne_paran(n):
    print(tekst)
