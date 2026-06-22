import random 
import matplotlib.pyplot as plt
class Citizen:
    def __init__(self,):
        self.money = 50
        self.happiness = 50
        self.gender = random.choice(['male','female'])
        self.social_status = random.choice(["poor","rich","middle-class"])

    def work(self):
        if self.gender=='male':
             self.money+=10
             self.happiness-=1/30 
        elif self.gender=="female":
           self.money+=9
           self.happiness-=1.25/30
        if self.social_status=="poor": 
            self.money-=2 
        elif self.social_status=="rich":
            self.money+=15 
        elif self.social_status=="middle-class":
          self.money+=10.5
    def daily_expenses(self):
        if self.social_status=="poor":
            cost = random.randint(3, 7)
            self.money -= cost
        elif self.social_status=="rich":
            cost = random.randint(7, 15)
            self.money -= cost
        elif self.social_status=="middle-class":
            cost = random.randint(5, 10)
            self.money -= cost

    def update_happiness(self):
        if self.social_status == "poor":
            self.happiness += random.normalvariate(-0.3, 5.0)
        elif self.social_status == "rich":
            rich_growth = random.normalvariate(-1.5, 2.0)
            rich_pull = (65 - self.happiness) * 0.1
            self.happiness += rich_growth + rich_pull
        else:
            short_term = random.normalvariate(1.2, 5.0)
            long_term_pull = max(0.0, (self.happiness - 35) * 0.08)
            self.happiness += short_term - long_term_pull

        self.happiness = max(0, min(100, self.happiness))



def storage(status):
   status_list=status
   status_list=[citizen.money for citizen in population if citizen.social_status==status]
   status_happy=[citizen.happiness for citizen in population if citizen.social_status==status]
   return status_list,status_happy
        
population=[]
rich_history_money=[] 
rich_history_happiness=[] 
poor_history_money=[]
poor_history_happiness=[]
middle_class_history_money=[]
middle_class_history_happiness=[]
for i in range(100):
 
   population.append(Citizen())
for day in range(3650):

    for citizen in population:
        citizen.work()
        citizen.daily_expenses()
        citizen.update_happiness()

    


    riich = storage("rich")
    pooor = storage("poor")
    middle = storage("middle-class")

    rich = riich[0]
    rich_happy = riich[1]

    poor = pooor[0]
    poor_happy = pooor[1]

    middle_class = middle[0]
    middle_class_happy = middle[1]

    rich_avg_money = sum(rich) / len(rich) if rich else 0
    rich_avg_happiness = sum(rich_happy) / len(rich_happy) if rich_happy else 0

    middle_class_avg_money = sum(middle_class) / len(middle_class) if middle_class else 0
    middle_class_avg_happiness = sum(middle_class_happy) / len(middle_class_happy) if middle_class_happy else 0

    poor_avg_money = sum(poor) / len(poor) if poor else 0
    poor_avg_happiness = sum(poor_happy) / len(poor_happy) if poor_happy else 0

    rich_history_money.append(rich_avg_money)
    rich_history_happiness.append(rich_avg_happiness)

    middle_class_history_money.append(middle_class_avg_money)
    middle_class_history_happiness.append(middle_class_avg_happiness)

    poor_history_money.append(poor_avg_money)
    poor_history_happiness.append(poor_avg_happiness)

plt.figure(figsize=(10, 5))

plt.subplot(2, 1, 1)

plt.plot(rich_history_money, label="Rich")
plt.plot(middle_class_history_money, label="Middle")
plt.plot(poor_history_money, label="Poor")

plt.title("Evolution of wealth")
plt.ylabel("Money")
plt.legend()
plt.subplot(2, 1, 2)

plt.plot(rich_history_happiness, label="Rich")
plt.plot(middle_class_history_happiness, label="Middle")
plt.plot(poor_history_happiness, label="Poor")

plt.title("Evolution of happiness")
plt.xlabel("Days")
plt.ylabel("Happiness")
plt.legend()
plt.tight_layout()
plt.show()
