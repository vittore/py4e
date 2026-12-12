import json

data = '''
[
  { "id" : "001",
    "x" : "2",
    "name" : "Chuck"
  } ,
  { "id" : "009",
    "x" : "7",
    "name" : "Brent"
  } ,
  { "id" : "017",
    "x" : "3",
    "name" : "Vittore"
  } ,
  { "id" : "025",
    "x" : "4",
    "name" : "Sandro"
  }
]'''

info = json.loads(data)
print('Numero di utenti:', len(info))

for item in info:
    print('Nome', item['name'])
    print('Id', item['id'])
    print('Attributo', item['x'])
