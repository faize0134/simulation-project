from world import World
import matplotlib.pyplot as plt

world = World(100)
world.run(200)

data = world.global_history

days = [d["day"] for d in data]

# --------------------
# DATA
# --------------------
poor = [d["poor_count"] for d in data]
middle = [d["middle_count"] for d in data]
rich = [d["rich_count"] for d in data]



money_poor = [d["poor_money"] for d in data]
money_middle = [d["middle_money"] for d in data]
money_rich = [d["rich_money"] for d in data]

happiness = [d["avg_happiness"] for d in data]
stress = [d["avg_stress"] for d in data]

mobility = [d["mobility_events"] for d in data]
upward = [d["upward_mobility"] for d in data]
downward = [d["downward_mobility"] for d in data]

# --------------------
# DASHBOARD FIGURE
# --------------------
fig, axs = plt.subplots(2, 2, figsize=(16, 10))

# 🏛 CLASSES SOCIALES
axs[0, 0].plot(days, poor, label="Poor", color="red")
axs[0, 0].plot(days, middle, label="Middle", color="orange")
axs[0, 0].plot(days, rich, label="Rich", color="green")
axs[0, 0].set_title("Social Classes")
axs[0, 0].legend()
axs[0, 0].grid()

# 💰 ECONOMY
axs[0, 1].plot(days, money_poor, color="red", label="Poor")
axs[0, 1].plot(days, money_middle, color="orange", label="Middle")
axs[0, 1].plot(days, money_rich, color="green", label="Rich")

axs[0, 1].set_title("Average Money by Class")
axs[0, 1].grid()
axs[0, 1].legend()
# 😊 WELL-BEING
axs[1, 0].plot(days, happiness, label="Happiness", color="green")
axs[1, 0].plot(days, stress, label="Stress", color="red")
axs[1, 0].set_title("Well-being")
axs[1, 0].legend()
axs[1, 0].grid()

# 🔄 MOBILITY
axs[1, 1].plot(days, mobility, label="Total", color="black")
axs[1, 1].plot(days, upward, label="Upward", color="green")
axs[1, 1].plot(days, downward, label="Downward", color="red")
axs[1, 1].set_title("Social Mobility")
axs[1, 1].legend()
axs[1, 1].grid()

plt.tight_layout()
plt.show()