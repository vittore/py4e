fname = input('Inserisci il nome del file: ')
fhand = open(fname)
count = 0
for line in fhand:
    if line.startswith('Subject:'):
        count = count + 1
print('Ci sono', count, "righe 'Subject' in", fname)
