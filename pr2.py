fn = input("Enter a file name: ")
with open (fn,'r') as f:
    print('Rows of even length:')
    for i in f:
        if (len(i)-1)%2==0: print(i,end='')
    print('Rows are not of even length:')
    f.seek(0)
    for i in f:
        if (len(i)-1)%2==1: print(i,end='')