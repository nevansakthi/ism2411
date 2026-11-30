# REFLECTION
# 1. Most surprising thing about lists:
#    (Write 2-3 sentences in your own words.)
#
# 2. Real business situation where a list beats Excel:
#    (Write 2-3 sentences about a job, internship, or class.)

# ---------- Exercise 1: Build the list ----------
inventory = ["pen", "notebook", "stapler", "tape", "marker"]
print(inventory)
print(len(inventory))

# ---------- Exercise 2: Index practice ----------
print(inventory[0])                    # first item
print(inventory[-1])                   # last item
print(inventory[len(inventory) // 2])  # middle item, computed

# ---------- Exercise 3: Slicing ----------
print(inventory[:3])    # first three
print(inventory[-2:])   # last two
print(inventory[::2])   # every other item

# ---------- Exercise 4: Modify ----------
inventory.append("envelope")
print(inventory)
inventory.remove("tape")
print(inventory)
inventory.sort()
print(inventory)

# ---------- Exercise 5: Tuple comparison ----------
coords = (40.7128, -74.0060)
try:
    coords[0] = 99
except TypeError as e:
    print("TypeError caught:", e)
    print("Tuples are immutable, so coordinates can't be changed by accident.")
print(coords)

# ---------- Exercise 6: Average of a list of sales ----------
sales = [100, 250, 75, 480, 200]
total = sum(sales)
count = len(sales)
average = total / count
print("Total:", total)
print("Average:", average)
print("Best:", max(sales))
print("Worst:", min(sales))

# ---------- Exercise 7: Accumulator pattern ----------
prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discounted = []
for price in prices:
    discounted.append(round(price * 0.90, 2))
print("Original:  ", prices)
print("Discounted:", discounted)

# ---------- Exercise 8: Filter above threshold ----------
sales = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]
high_sales = []
for s in sales:
    if s > 300:
        high_sales.append(s)
print(high_sales)
print("Count:", len(high_sales))
print("Avg:", round(sum(high_sales) / len(high_sales), 2))