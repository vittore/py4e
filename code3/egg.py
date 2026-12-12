fname = input('Inserisci il nome del file: ')
if fname == 'na na boo boo':
    print('GNE GNE GNE - Ci sei cascato!')
    exit()

try:
    fhand = open(fname)
except:
    print('Impossibile aprire il file:', fname)
    exit()
count = 0
for line in fhand:
    if line.startswith('Subject:'):
        count = count + 1
print('Ci sono', count, "righe 'Subject' in", fname)
