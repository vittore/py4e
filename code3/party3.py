class PartyAnimal:

   def __init__(self):
     self.x = 0

   def party(self) :
     self.x = self.x + 1
     print("Finora",self.x)

an = PartyAnimal()
print ("Tipo", type(an))
print ("Dir ", dir(an))
print ("Tipo", type(an.x))
print ("Tipo", type(an.party))
