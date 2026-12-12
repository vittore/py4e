total = 0
count = 0
while (True):
    inp = input('Inserisci un numero: ')
    if inp == 'fatto': break
    value = float(inp)
    total = total + value
    count = count + 1

average = total / count
print('Media:', average)
