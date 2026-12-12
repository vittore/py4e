# Search for lines that start with From and have an at sign
import re
hand = open('mbox.txt')
search = input('Inserisci un\'espressione regolare: ')
count = 0
for line in hand:
    line = line.rstrip()
    if re.search(search, line): count = count + 1

print('mbox.txt ha', count, 'righe che corrispondono a', search)
