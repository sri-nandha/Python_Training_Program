class VISACard:
    def __init__(self,holder_name,card_number):
        self.holder_name=holder_name
        self.card_number=card_number
    def diaplay_detail(self):
        print(self.holder_name)
        print(self.card_number)
    def computer_reward_points(self,purchase_type,amount):
        return amount*0.01
class HPVISACard(VISACard):
    def computer_reward_points(self, purchase_type, amount):
       base_points=super().computer_reward_points(purchase_type,amount)
       if purchase_type=="Fuel":
           return base_points+10.0
       return base_points

card_type=input("Enter VISA/HPVISA").strip()
if card_type not in["VISA","HPVISA"]:
 print("INVLID CARD CHOICE")
else:
    holder_name=input("enter the name: ").strip()
    card_number=input("enter the card number: ").strip()
    amount=float(input("entr the amount: ").strip())
    purchase_type=input("enter the type: ").strip()
    if card_type=="VISA":
        card=VISACard(holder_name,card_number)
    elif card_type=="HPVISA":
        card=HPVISACard(holder_name,card_number)
    card.diaplay_detail()
    card.computer_reward_points(purchase_type,amount)