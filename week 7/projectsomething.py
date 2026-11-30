# =============================================================================
# SELF-ASSESSMENT ANSWERS
#
# 1. [Write this one yourself after you do Exercise 5. Say which bug you
#    spotted first and how you found it (traceback, print() statement, talking
#    it through out loud, or only after asking AI), and what that tells you
#    about your debugging instincts.]
#
# 2. apply_discount(price, tier) takes two inputs: a price (a number) and a
#    tier (a string such as "gold", "silver", or "bronze"). It looks up the
#    discount for that tier (gold 15%, silver 10%, bronze 5%, and 0% for
#    anything else) and returns the price after the discount is taken off. It
#    does not print anything; it just hands the new price back. A colleague
#    could use it without reading the body, because the name says what it does
#    and the inputs and the return value are easy to predict.
# =============================================================================


# --- Exercise 1 ---
def calculate_tax(price, rate):
    return price * rate


print(f"Tax on $100 at 7%: ${calculate_tax(100, 0.07):.2f}")
print(f"Tax on $250 at 8%: ${calculate_tax(250, 0.08):.2f}")


# --- Exercise 2 ---
def apply_discount(price, tier):
    if tier == "gold":
        discount = 0.15
    elif tier == "silver":
        discount = 0.10
    elif tier == "bronze":
        discount = 0.05
    else:
        discount = 0.0
    return price * (1 - discount)


price = 200
print(f"gold:   ${apply_discount(price, 'gold'):.2f}")
print(f"silver: ${apply_discount(price, 'silver'):.2f}")
print(f"bronze: ${apply_discount(price, 'bronze'):.2f}")
print(f"none:   ${apply_discount(price, 'none'):.2f}")


# --- Exercise 3 ---
def final_price(price, tier, tax_rate):
    discounted = apply_discount(price, tier)
    return discounted + calculate_tax(discounted, tax_rate)


discounted = apply_discount(200, "gold")
with_tax = discounted + calculate_tax(discounted, 0.07)
print(f"After gold discount: ${discounted:.2f}")
print(f"After tax: ${with_tax:.2f}")
print(f'final_price(200, "gold", 0.07) = ${final_price(200, "gold", 0.07):.2f}')


# --- Exercise 4 ---
orders = [(200, "gold"), (150, "silver"), (80, "bronze"), (500, "none")]
for price, tier in orders:
    total = final_price(price, tier, 0.07)
    print(f"Price: ${price} | Tier: {tier} | Final: ${total:.2f}")


# --- Exercise 5 ---
# [Paste your FIXED version of broken_sales.py here. Before each fix, write a
# comment in your own words describing the bug and how you are fixing it.]


# --- Exercise 6 ---
# Scope: a variable created inside a function is local, so it only exists
# while that function runs. A variable created outside any function is global.
# Assigning x = 999 inside double_it() makes a brand-new local x; it does not
# change the global x. That's why the global x is still 100 afterward.
x = 100  # global variable


def double_it():
    x = 999  # local variable, different from the global x
    return x * 2


print(x)            # 100 (global x)
print(double_it())  # 1998 (uses the local x = 999)
print(x)            # 100 (global x was never changed)