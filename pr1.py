fn = input("Enter a file name: ")
f = open(fn,'w')
print('Enter the lines to write to the file')
print('To finish, type "end." without quotation marks')
s = input()
while s!='end.':
    f.write(s+'\n')
    s = input()
f.close()