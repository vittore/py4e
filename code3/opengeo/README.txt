Usare l'API di OpenStreetMap con un database e visualizzare i dati
su una mappa OpenStreetMap.

In questo progetto usiamo l'API gratuita di OpenStreetMap (il servizio
Nominatim) per trasformare in posizioni geografiche i nomi di università
inseriti dagli utenti, e poi mettiamo i dati elaborati su una mappa
OpenStreetMap.

Nota: su Windows ti consigliamo di usare il terminale PowerShell, così
non hai problemi a visualizzare i caratteri UTF-8.

Per vedere e modificare il database devi installare il programma
DB Browser for SQLite:

https://sqlitebrowser.org/

Le condizioni d'uso del servizio Nominatim chiedono di non superare una
richiesta al secondo (il servizio è gratuito: se generassimo moltissime
richieste in poco tempo, probabilmente ci bloccherebbero presto l'accesso
all'API). Per questo dividiamo il lavoro in due fasi.

Nella prima fase prendiamo i dati di input dal file where.data, li
leggiamo una riga alla volta, recuperiamo la risposta geocodificata del
server Nominatim e la memorizziamo in un database (il file
opengeo.sqlite). Prima di usare l'API di geocodifica controlliamo se
abbiamo già i dati di quella riga, così se rilanciamo il programma non
dobbiamo chiedere di nuovo all'API gli stessi dati.

Puoi ricominciare da zero in qualsiasi momento cancellando il file
opengeo.sqlite.

Esegui il programma geoload.py. Il programma legge le righe di input dal
file where.data e per ognuna controlla se è già nel database; se non
abbiamo i dati della località, chiede all'API di geocodifica di
recuperarli e li memorizza in SQLite.

Ecco un esempio di esecuzione quando nel database ci sono già alcuni
dati:

python3 geoload.py

Già nel database AGH University of Science and Technology

Già nel database Academy of Fine Arts Warsaw Poland

Già nel database American University in Cairo

Già nel database Arizona State University

Già nel database Athens Information Technology

Recupero di https://py4e-data.dr-chuck.net/opengeo?q=BITS+Pilani
Recuperati 794 caratteri {"type":"FeatureColl

Recupero di https://py4e-data.dr-chuck.net/opengeo?q=Babcock+University
Recuperati 760 caratteri {"type":"FeatureColl

Recupero di https://py4e-data.dr-chuck.net/opengeo?q=Banaras+Hindu+University
Recuperati 866 caratteri {"type":"FeatureColl

...

Le prime cinque località sono già nel database, quindi vengono saltate.
Il programma scorre i dati fino a quando trova località non ancora
salvate e comincia a chiederle all'API.

Il programma geoload.py si può fermare in qualsiasi momento, e il codice
contiene un contatore (la variabile 'count') che puoi usare per limitare
il numero di chiamate all'API di geocodifica a ogni esecuzione.

Una volta caricati i dati in opengeo.sqlite, puoi visualizzarli con
geodump.py. Questo programma legge il database e scrive il file where.js
con le località, la latitudine e la longitudine, in forma di codice
JavaScript eseguibile. Il file ZIP che hai scaricato contiene già un
where.js generato, ma puoi generarlo di nuovo per provare il programma
geodump.py.

Il programma geodump.py si lancia così:

python3 geodump.py

AGH University of Science and Technology, Czarnowiejska, Czarna Wieś, Krowodrza, Kraków,
Lesser Poland Voivodeship, 31-126, Poland 50.065703299999996 19.918958667058632
Academy of Fine Arts, Krakowskie Przedmieście, Northern Śródmieście,
Śródmieście, Warsaw, Masovian Voivodeship, 00-046, Poland 52.2397515
21.015564130658333
...
260 righe scritte in where.js
Apri where.html in un browser per vedere i dati

Il file where.html contiene HTML e JavaScript che visualizzano una mappa
OpenStreetMap con la libreria OpenLayers. La pagina legge i dati più
recenti dal file where.js per sapere che cosa visualizzare. Ecco il
formato del file where.js:

myData = [
[50.065703299999996,19.918958667058632, 'AGH University of Science and Technology, Czarnowiejs
ka, Czarna Wieś, Krowodrza, Kraków, Lesser Poland Voivodeship, 31-126, Poland '],
[52.2397515,21.015564130658333, 'Academy of Fine Arts, Krakowskie Przedmieście
e, Śródmieście Północne, Śródmieście, Warsaw, Masovian Voivodeship, 00-046,
Poland'],
   ...
];

È una lista di liste scritta in JavaScript. La sintassi delle liste in
JavaScript è molto simile a quella di Python.

Per vedere le località sulla mappa, apri il file where.html nel browser.
Puoi fare clic su ogni segnaposto della mappa per scoprire la località
che l'API di geocodifica ha restituito per l'input inserito dall'utente.
Se aprendo il file where.html non vedi nessun dato, controlla che
JavaScript sia attivo nel browser e guarda nella console per
sviluppatori se ci sono errori.

Lo sfondo della mappa viene dalle tessere (tile) di OpenStreetMap. I
server principali delle tessere OSM bloccano le pagine aperte come file
locale, quindi where.html usa al loro posto il server delle tessere di
OpenStreetMap Germania.
