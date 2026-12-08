from math import sqrt, ceil

with open('example.txt', 'r') as f:
    data = f.read().splitlines()

seed = data[0].split()[1]
password_start = int(data[1].split(': ')[1]) 
password_length = int(data[2].split(': ')[1])
cycles_num = ceil((-1 + sqrt(1 + 8*((password_start+password_length)-len(seed)))) / 2) 
password = seed
for i in range(0, cycles_num+1):    
    password += password[i-1:i-1+i][::-1]

print(password[password_start-1:password_start+password_length-1])