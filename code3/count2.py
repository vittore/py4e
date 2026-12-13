import string

fname = input('Inserisci il nome del file: ')
try:
    fhand = open(fname)
except:
    print('Impossibile aprire il file:', fname)
    exit()

counts = dict()
for line in fhand:
    line = line.rstrip()
    # I primi due parametri sono stringhe vuote
    line = line.translate(line.maketrans("", "", string.punctuation))
    line = line.lower()
    words = line.split()
    for word in words:
        if word not in counts:
            counts[word] = 1
        else:
            counts[word] += 1

print(counts)
