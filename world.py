from Citizen import Citizen

class World:

    def __init__(self, n):
        self.citizens = [Citizen() for _ in range(n)]
        self.day = 0

        self.global_history = []
        self.individual_history = []
        self.mobility_events = 0
        self.upward_mobility = 0
        self.downward_mobility = 0

    def step(self):
        self.day += 1

        total_money = 0
        total_happiness = 0
        total_stress = 0
        rich_money=[]
        poor_money=[]
        middle_money=[]
        
        for i, citizen in enumerate(self.citizens):
            old_status = citizen.social_status
            
            income = citizen.work()
            expense = citizen.spend()

            citizen.update_stress(income, expense)
            citizen.update_happiness()
            citizen.update_social_mobility()
            new_status = citizen.social_status   # 👈 AJOUT ICI
           
        

            if old_status != new_status:
                self.mobility_events += 1

                if old_status == "poor" and new_status == "middle_class":
                 self.upward_mobility += 1
                elif old_status == "middle_class" and new_status == "rich":
                 self.upward_mobility += 1
                elif old_status == "rich" and new_status == "middle_class":
                 self.downward_mobility += 1
                elif old_status == "middle_class" and new_status == "poor":
                 self.downward_mobility += 1

            total_money += citizen.money
           
            
            if new_status=="rich":
              rich_money.append(citizen.money)
            elif new_status=="poor":
              poor_money.append(citizen.money)
            else :
              middle_money.append(citizen.money)
            
            total_happiness += citizen.happiness
            total_stress += citizen.stress

            # stockage individuel
            
        n = len(self.citizens)
        poor_count = 0
        middle_count = 0
        rich_count = 0

        for c in self.citizens:
         if c.social_status == "poor":
          poor_count += 1
         elif c.social_status == "middle_class":
          middle_count += 1
         elif c.social_status == "rich": 
          rich_count += 1
        # stockage global
        self.global_history.append({
            "day": self.day,
            "avg_money": total_money / n,
            "avg_happiness": total_happiness / n,
            "avg_stress": total_stress / n,
            "mobility_events": self.mobility_events,
            "upward_mobility": self.upward_mobility,
            "downward_mobility": self.downward_mobility,
            "poor_count": poor_count,
            "middle_count": middle_count,
            "rich_count": rich_count,
            "rich_money": sum(rich_money) / len(rich_money) if len(rich_money) > 0 else 0,
            "middle_money": sum(middle_money) / len(middle_money) if len(middle_money) > 0 else 0,
            "poor_money": sum(poor_money) / len(poor_money) if len(poor_money) > 0 else 0,
            
        })
    def run(self, days):
        for day in range(days):
            self.step()
            if self.day % 365 == 0:
                for citizen in self.citizens:
                    citizen.yearly_update()
    