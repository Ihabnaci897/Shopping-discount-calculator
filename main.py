# ================================
# SHOPPING DISCOUNT CALCULATOR
# ================================

# ---------- PART 1: retry loop ----------
valid = False
while not valid: 
    # ---------- PART 2: input and calculation ----------
    try:
        billAmount = int(input("Bill Amount: "))
        discountPercent = int(input("Discount Percent: "))
        people = int(input("Number of people: "))
        discountAmount = billAmount * discountPercent / 100
        finalBill = billAmount - discountAmount
        personPays = finalBill / people
        # ---------- PART 3: handle errors ----------
    except ValueError:
        print("Please type numbers only.")
    except ZeroDivisionError:
        print("People can not be 0")
    # ---------- PART 4: else and finally ----------
    else:
        print("Final Bill:", finalBill)
        print("Each Person pays:", personPays)
        valid = True
    finally:
        print("Attempt Finished")
