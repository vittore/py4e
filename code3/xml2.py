import xml.etree.ElementTree as ET

input = '''
<stuff>
  <users>
    <user x="2">
      <id>001</id>
      <name>Chuck</name>
    </user>
    <user x="7">
      <id>009</id>
      <name>Brent</name>
    </user>
    <user x="3">
      <id>017</id>
      <name>Vittore</name>
    </user>
    <user x="4">
      <id>025</id>
      <name>Sandro</name>
    </user>
  </users>
</stuff>'''

stuff = ET.fromstring(input)
lst = stuff.findall('users/user')
print('Numero di utenti:', len(lst))

for item in lst:
    print('Nome', item.find('name').text)
    print('Id', item.find('id').text)
    print('Attributo', item.get('x'))
