# Feed Cost Calculator

print("Feed Cost Calculator ")
print("---------------------------")

days = int(input("Enter the number of days to calculate cost: "))

groups = []   # to store all animal groups

# Keep asking user for groups until they type 'no'
while True:
    group_name = input("\nEnter group name (cow): ")
    num_animals = int(input(f"Enter number of {group_name}: "))
    feed_kg = float(input(f"Enter feed per animal per day (kg): "))
    cost_per_kg = float(input(f"Enter cost per kg of feed: "))
    wastage = float(input(f"Enter wastage percentage (e.g., 5 for 5%): "))


    groups.append({
        "name": group_name,
        "num": num_animals,
        "feed": feed_kg,
        "cost": cost_per_kg,
        "waste": wastage
    })

    more = input("Do you want to add another group? (yes/no): ").lower()
    if more == "no":
        break

print("\n📊 Feed Cost Summary 📊")
total_cost = 0


for g in groups:
    daily_cost = g["num"] * g["feed"] * g["cost"] * (1 + g["waste"] / 100)
    period_cost = daily_cost * days

    print(f"\nGroup: {g['name']}")
    print(f"  Animals: {g['num']}")
    print(f"  Feed/animal/day: {g['feed']} kg")
    print(f"  Cost per kg: {g['cost']} BDT")
    print(f"  Wastage: {g['waste']}%")
    print(f"  Daily cost: {daily_cost:.2f} BDT")
    print(f"  {days}-day cost: {period_cost:.2f} BDT")

    total_cost += period_cost

print("\n---------------------------------")
print(f"Total Feed Cost for {days} days = {total_cost:.2f} BDT")
print("---------------------------------")
