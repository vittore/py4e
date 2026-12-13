# Cerca le righe che iniziano con From e un carattere,
# seguiti da un numero di due cifre tra 00 e 99 e da ':'
# Poi stampa il numero se ne trova uno
import re
hand = open('mbox-short.txt')
for line in hand:
    line = line.rstrip()
    x = re.findall('^From .* ([0-9][0-9]):', line)
    if len(x) > 0: print(x)
