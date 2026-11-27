import os
import pandas as pd
file_path: str = "users.csv"

#user.csv
def saver(username,ic_number):
        user_dirct = {"UserID": username, "IC Number": ic_number}
        new_df = pd.DataFrame([user_dirct])
        if os.path.exists("users.csv"):
            old_df = pd.read_csv(file_path)
            combined_df = pd.concat([old_df, new_df], ignore_index=True)
        else:
            combined_df = new_df
        combined_df.to_csv("users.csv", index=False)

#register(limitation)
def check_id(username):
    if username =="":
        print("Username is empty. Please try again")
        return False
    else:
        return True
def check_ic_number(ic_number):
    if len(ic_number) != 12 or not ic_number.isdigit():
        print("IC number must be 12 digits Letters,Space,Special Character (-) are not allowed."
              " Please try again")
        return False
    else:
        return True
#check user exists
def check_user(username, ic_number):
    if not os.path.exists("users.csv"):
        return False
    df = pd.read_csv(file_path)
    for index, row in df.iterrows():
        if str(row["UserID"]) == username:
            print("Username already exists. Please try again.")
            return True
        if str(row["IC Number"]) == ic_number:
            print("IC number already exists. Please try again.")
            return True
    return False

#Login(limitation)
def login_user(username, password):
    if not os.path.exists("users.csv"):
        print("No registered users found. Please register first.")
        return False
    df = pd.read_csv("users.csv", dtype=str)  # type: ignore
    for index, row in df.iterrows():
        if str(row["UserID"]) == username:
            saved_ic = str(row["IC Number"])
            if password == saved_ic[-4:]:
                print("Login successful!")
                return True
            else:
                print("Incorrect password.")
                return False
    print("User ID not found.")
    return False

#Calculation
def calculate_progressive_tax(chargeable_income):
    if chargeable_income <= 5000:
        tax = 0
    elif chargeable_income <= 20000:
        tax = (chargeable_income - 5000) * 0.01
    elif chargeable_income <= 35000:
        tax = 150 + (chargeable_income - 20000) * 0.03
    elif chargeable_income <= 50000:
        tax = 600 + (chargeable_income - 35000) * 0.06
    elif chargeable_income <= 70000:
        tax = 1500 + (chargeable_income - 50000) * 0.11
    elif chargeable_income <= 100000:
        tax = 3700 + (chargeable_income - 70000) * 0.19
    elif chargeable_income <= 400000:
        tax = 9400 + (chargeable_income - 100000) * 0.25
    elif chargeable_income <= 600000:
        tax = 84400 + (chargeable_income - 400000) * 0.26
    elif chargeable_income <= 2000000:
        tax = 136400 + (chargeable_income - 600000) * 0.28
    else:
        tax = 528400 + (chargeable_income - 2000000) * 0.30
    return round(tax, 2)


def calculate_tax(annual_income, tax_relief):
    chargeable_income = annual_income - tax_relief
    if chargeable_income < 0:
        chargeable_income = 0
    tax_before_rebate = calculate_progressive_tax(chargeable_income)

    if chargeable_income <= 35000:
        rebate = 400
    else:
        rebate = 0
    final_tax = tax_before_rebate - rebate

    if final_tax < 0:
        final_tax = 0

    return round(chargeable_income, 2), round(tax_before_rebate, 2), round(rebate, 2), round(final_tax, 2)

#save
def save_tax_record(username, income, relief, c_income, tax_before, rebate, final_tax):
    record_list = [username, 2026, income, relief, c_income, tax_before, rebate, final_tax]

    record_dict = {
        "User ID": record_list[0],
        "Year of Assessment": record_list[1],
        "Annual Income": record_list[2],
        "Total Tax Relief": record_list[3],
        "Chargeable Income": record_list[4],
        "Tax Before Rebate": record_list[5],
        "Tax Rebate": record_list[6],
        "Final Tax Payable": record_list[7]}

    new_df = pd.DataFrame([record_dict])
    if os.path.exists("tax_records.csv"):
        old_df = pd.read_csv("tax_records.csv")
        combined_df = pd.concat([old_df, new_df], ignore_index=True)
    else:
        combined_df = new_df

    combined_df.to_csv("tax_records.csv", index=False)
    print("Record saved successfully!")

#tax calculator
def tax_calculation(username):
    income = input("Enter Annual Income (RM): ")
    relief = input("Enter Total Tax Relief (RM): ")

    if not income.isdigit() or not relief.isdigit():
        print("Invalid input. Please enter valid amount greater than 0.")
        return

    income = float(income)
    relief = float(relief)
    c_income, tax_before, rebate, final_tax =calculate_tax(income, relief)

    print(f"Chargeable Income : RM {c_income:.2f}")
    print(f"Tax Before Rebate : RM {tax_before:.2f}")
    print(f"Tax Rebate        : RM {rebate:.2f}")
    print(f"Final Tax Payable : RM {final_tax:.2f}")

    while True:
        save = input("Do you want to save this record? (y/n): ")
        if save == "y" or save == "Y":
            save_tax_record(username, income, relief, c_income, tax_before, rebate, final_tax)
            break
        elif save == "n" or save == "N":
            print("Record not saved.")
            break
        else:
            print("Invalid input. Please enter y or n.")

#history
def view_tax_history():
    if not os.path.exists("tax_records.csv"):
        print("No tax records found yet.")
        return

    pd.options.display.float_format = '{:.2f}'.format
    df = pd.read_csv("tax_records.csv")
    print("==== Saved Tax Records ====")
    print(df)