class VISACARD:
    def __init__(self,holder_name,card_number):
        self.holder_name=holder_name
        self.card_number=card_number
    def display_details(self):
        print(self.holder_name)
        print(self.card_number)
    def compute_rewards(self,amount):
        reward=amount*0.01
        print("The reward for VISACARD is:",reward)

class HPVISACARD(VISACARD):
    def compute_rewards(self,purchase_type,amount):
        reward=amount*0.01
        if purchase_type=="fuel":
            reward+=10
        print("The reward for HYVISACARD is :",reward)
# INPUT
card_type=input("entre VISA/HPVIAS").strip()
if card_type not in ["VISA","HPVISA"]:
    print("INVALID CARD CHOICE")

else:
    holder_name=input("enter the name:").strip()
    card_number=input("enter the card number").strip()
    amount=float(input("enter the amount"))
    purchase_type=input("enter the purchase type:").strip()
    if card_type=="VISA":
        card=VISACARD(holder_name,card_number)
    else:
        card=HPVISACARD(holder_name,card_number)

    card.display_details()
    card.compute_rewards(purchase_type,amount)    