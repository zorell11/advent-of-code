with open('input.txt') as f:
    data = f.read().splitlines()

total = 0

for barcode in data:
    for k in range(1,len(barcode)+1):
        check = 0
        for n in range(k):
            if len(set(barcode[n::k]) - {'?'}) <= 1:
                check +=1
        if check == k:
            total += k
            break
        
print(total)