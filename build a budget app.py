#build a budget app
class Category:
    def __init__(self, name):
        self.name=name
        self.ledger=[]

    def deposit(self,amount,description=""):
        self.ledger.append({'amount': amount, 'description': description})
    
    def withdraw (self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({"amount" : -amount, 'description': description})
            return True
        else:
           return False
    
    def get_balance(self):
        balance=0
        for i in self.ledger:
            balance+=i["amount"]
        return balance

    def transfer(self, amount, Destination):
        #this double checks i can avoid by using only withdraw since it checks it already
        if self.check_funds(amount):
            self.withdraw(amount,f'Transfer to {Destination.name}')
            Destination.deposit(amount, f'Transfer from {self.name}')
            return True
        else:
            return False

    def check_funds(self,amount):
        if self.get_balance() >= amount:
            return True
        else:
            return False

    def __str__(self):
        stars = "*"
        calc = (30 - len(self.name)) // 2 
        right_stars = stars * (calc + 1) if len(self.name) % 2 != 0 else stars * calc
        title = stars*calc + self.name + right_stars
        output= title+'\n'
        for item in self.ledger:
           final_amount= f"{item['amount']:.2f}"
           final_desc = item['description'][:23]
           calc_2 =30-(len(final_amount) + len(final_desc))
           space=" "
           together=final_desc+(calc_2*space)+final_amount
           output += together + "\n"
        output += f"Total: {self.get_balance()}"
        return output
def create_spend_chart(categories):
    #return bar chart string
    cate_calc=0
    dict_cate={}
    chart_string = "Percentage spent by category\n"
    #   category isnt class cuz not capital
    for category in categories:
        dict_cate[category] = 0
        for item in category.ledger:
            if item['amount'] <=0:
                dict_cate[category] += item["amount"]
                cate_calc+=item['amount']
    precent_dict={}
    for key,val in dict_cate.items():
        precentage= (((val/cate_calc)*100)//10)*10
        precent_dict[key]=precentage
    ren=""
    for r in range(100, -1, -10):
        if r == 100:
            ren = f'{r}|'
        elif r == 0:
            ren = f'  {r}|'
        else:
            ren = f' {r}|'
        for key, val in precent_dict.items():
            if val >= r:
                ren += " o "
            else:
                ren += "   "
        chart_string += ren + " \n"
    line = "    "+(len(precent_dict)*3)*'-'+'-'
    chart_string += line + "\n"
    max_len = 0
    for category in categories:
        if len(category.name) > max_len:
            max_len = len(category.name)
    for i in range(max_len):
        row_str = "     "  
        for category in categories:
            name = category.name
            if i < len(name):
                row_str += name[i] + "  "
            else:
                row_str += "   " 
        chart_string += row_str
        if i < max_len - 1:
            chart_string += "\n"
    return chart_string
