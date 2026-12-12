numlist = list()
while (True):
    inp = input('Inserisci un numero: ')
    if inp == 'fatto': break
    value = float(inp)
    numlist.append(value)

average = sum(numlist) / len(numlist)
print('Media:', average)
