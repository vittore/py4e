from party import PartyAnimal

class CricketFan(PartyAnimal):

   def __init__(self, nam) :
       super().__init__(nam)
       self.points = 0

   def six(self):
      self.points = self.points + 6
      self.party()
      print(self.name,"punti",self.points)

s = PartyAnimal("Marta")
s.party()
j = CricketFan("Marco")
j.party()
j.six()
print(dir(j))
