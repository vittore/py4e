class PartyAnimal:

   def __init__(self):
     self.x = 0
     print('Sono stato costruito')

   def party(self) :
     self.x = self.x + 1
     print('Finora',self.x)

   def __del__(self):
     print('Sono stato distrutto', self.x)

an = PartyAnimal()
an.party()
an.party()
an = 42
print('an contiene',an)
