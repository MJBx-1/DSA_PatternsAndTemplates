##Programm to Convert Decimal to Binary and ViceVersa

a=10
inBinary=bin(a)[2:]
print(f'{a} in binary form: {inBinary}')

##Binary to Dec
backToDec=int(inBinary,2)
print(f'{inBinary} converted to Dec: {backToDec}')