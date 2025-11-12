import random as rnd
n = int(input('Specify the dimension of the matrix:'))
m = []
for i in range(n):
    a = []
    for j in range(n):
        x = rnd.randint(1,9)
        a.append(x)
    m.append(a)
fn = input("Enter a file name: ")
with open (fn, 'w') as f:
    for i in m:
        for j in i:
            print(str(j), sep='', end=' ',file=f)
        print('',file=f)