import random
import math

class Citizen:
    def __init__(self):
        self._mobility_progress=0
        self.happiness = 50
        self.stress = 50

        self.age = random.uniform(20, 50)
       

        self.social_status = random.choices(
            ["poor", "middle_class", "rich"],
            weights=[0.3, 0.5, 0.2],
            k=1
        )[0]

        if self.social_status == "poor":
            self.money = random.uniform(10, 20)
            self.skills = random.uniform(5, 20)

        elif self.social_status == "middle_class":
            self.money = random.uniform(25, 40)
            self.skills = random.uniform(15, 35)

        else:
            self.money = random.uniform(50, 75)
            self.skills = random.uniform(25, 50)

        self.energy = 100 * math.exp(-((self.age - 25) ** 2) / 30)

    def yearly_update(self):

        self.age += 1

        self.energy = 100 * math.exp(-((self.age - 25) ** 2) / 30)
        
        self.skills += (self.energy / 100) * (100 / (100 + self.skills))
        
    def update_stress(self, income, expenses):
        if income <= 0:
            ratio = 1
        else:
            ratio = expenses / income

        money_pressure = 1 - (self.money / 100)
        energy_pressure = 1 - (self.energy / 100)

        target = (
            ratio * 60 +
            money_pressure * 20 +
            energy_pressure * 20
        )

        self.stress += (target * 100 - self.stress) * 0.1

        self.stress = max(0, min(100, self.stress))
    def work(self):
     income = self.skills * 0.5
     self.money += income
     self.stress += 0.5
     return income
   
    def spend(self):

     base = random.uniform(0.5, 2.5)

     if self.social_status == "poor":
        multiplier = 0.8
     elif self.social_status == "middle_class":
       multiplier = 1.0
     else:  # rich
        multiplier = 1.5

     expense = base * multiplier

     if self.money >= expense:
        self.money -= expense
        return expense
     return 0
    def update_happiness(self):

     target=(
        (self.energy) * 0.3 +
        (self.money / 50) * 0.3 +
        (100 - self.stress) * 0.4
    )

     self.happiness += (target - self.happiness) * 0.1
     self.happiness = max(0, min(100, self.happiness))
    def update_social_mobility(self):

     money_factor = self.money / 10
     stress_factor = self.stress / 2

     score = self.skills + money_factor - stress_factor

     if score > 70:
        target_class = "rich"
     elif score > 30:
        target_class = "middle_class"
     else:
        target_class = "poor"

     if target_class != self.social_status:
        self._mobility_progress += 1
     else:
        self._mobility_progress = 0

     if self._mobility_progress >= 3:
        self.social_status = target_class
        self._mobility_progress = 0
