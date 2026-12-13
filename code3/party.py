class PartyAnimal:

   def __init__(self, nam):
     self.x = 0
     self.name = nam
     print(self.name + ': oggetto costruito')

   def party(self) :
     self.x = self.x + 1
     print(self.name,'conteggio feste',self.x)
