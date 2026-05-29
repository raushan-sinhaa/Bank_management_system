import streamlit as st
from bank import Bank

bank = Bank()

st.title("🏦 Bank Management System")

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Check Details",
        "Update Details",
        "Delete Account"
    ]
)

# Create Account
if menu == "Create Account":

    st.header("Create New Account")

    name = st.text_input("Name")
    age = st.number_input("Age", min_value=1)
    email = st.text_input("Email")
    pin = st.text_input("4 Digit PIN", type="password")

    if st.button("Create Account"):

        success, message = bank.create_account(
            name,
            age,
            email,
            pin
        )

        if success:
            st.success("Account Created Successfully")
            st.json(message)

        else:
            st.error(message)

# Deposit
elif menu == "Deposit Money":

    st.header("Deposit Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Deposit"):

        success, message = bank.deposit(acc, pin, amount)

        if success:
            st.success(message)
        else:
            st.error(message)

# Withdraw
elif menu == "Withdraw Money":

    st.header("Withdraw Money")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")
    amount = st.number_input("Amount", min_value=1)

    if st.button("Withdraw"):

        success, message = bank.withdraw(acc, pin, amount)

        if success:
            st.success(message)
        else:
            st.error(message)

# Details
elif menu == "Check Details":

    st.header("Account Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Show Details"):

        success, data = bank.get_details(acc, pin)

        if success:
            st.json(data)
        else:
            st.error(data)

# Update
elif menu == "Update Details":

    st.header("Update Details")

    acc = st.text_input("Account Number")
    pin = st.text_input("Old PIN", type="password")

    new_name = st.text_input("New Name")
    new_email = st.text_input("New Email")
    new_pin = st.text_input("New PIN", type="password")

    if st.button("Update"):

        success, message = bank.update_details(
            acc,
            pin,
            new_name,
            new_email,
            new_pin
        )

        if success:
            st.success(message)
        else:
            st.error(message)

# Delete
elif menu == "Delete Account":

    st.header("Delete Account")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Delete"):

        success, message = bank.delete_account(acc, pin)

        if success:
            st.success(message)
        else:
            st.error(message)
