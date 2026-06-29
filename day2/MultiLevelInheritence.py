class grandfather:
    def skill(self):
        print("reading current affairs")
class father(grandfather):
    def fatherskill(self):
        print("makes money")
class son(father):
   def sonskill (self):
       print("watch reel")

son=son()
son.sonskill()
son.fatherskill()
son.skill()

