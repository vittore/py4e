import socket

# Qui si usa HTTP 1.0: non tutti i server supportano il protocollo più vecchio
# Prova http://data.pr4e.org/romeo.txt se il tuo server non funziona

url = input('Enter: ')
words = url.split('/')
host = words[2]

mysock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
mysock.connect((host, 80))
mysock.send(('GET '+url+' HTTP/1.0\r\n\r\n').encode())

while True:
    data = mysock.recv(512)
    if (len(data) < 1):
        break
    print(data.decode(), end='')

mysock.close()
