from Citizen import Citizen

class World:

    def __init__(self, n):
        self.citizens = [Citizen() for _ in range(n)]
        self.day = 0

        self.global_history = []
        self.individual_history = []

    def step(self):
        self.day += 1

        total_money = 0
        total_happiness = 0
        total_stress = 0

        for i, citizen in enumerate(self.citizens):

            income = citizen.work()
            expense = citizen.spend()

            citizen.update_stress(income, expense)
            citizen.update_happiness()

            total_money += citizen.money
            total_happiness += citizen.happiness
            total_stress += citizen.stress

            # stockage individuel
            self.individual_history.append({
                "day": self.day,
                "citizen_id": i,
                "money": citizen.money,
                "happiness": citizen.happiness,
                "stress": citizen.stress,
                "social_status": citizen.social_status
            })

        n = len(self.citizens)

        # stockage global
        self.global_history.append({
            "day": self.day,
            "avg_money": total_money / n,
            "avg_happiness": total_happiness / n,
            "avg_stress": total_stress / n
        })
    def run(self, days):
        for day in range(days):
            self.step()
            if self.day % 365 == 0:
                for citizen in self.citizens:
                    citizen.yearly_update()