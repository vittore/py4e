# Cerca le righe che iniziano con From e hanno una chiocciola
import re
hand = open('mbox.txt')
search = input('Inserisci un\'espressione regolare: ')
count = 0
for line in hand:
    line = line.rstrip()
    if re.search(search, line): count = count + 1

print('mbox.txt ha', count, 'righe che corrispondono a', search)
