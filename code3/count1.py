fname = input('Inserisci il nome del file: ')
try:
    fhand = open(fname)
except:
    print('Impossibile aprire il file:', fname)
    exit()

counts = dict()
for line in fhand:
    words = line.split()
    for word in words:
        if word not in counts:
            counts[word] = 1
        else:
            counts[word] += 1

print(counts)
