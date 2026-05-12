import streamlit as st
from hello import Bank

st.set_page_config(
    page_title="Bank Management System",
    page_icon="🏦",
    layout="centered"
)

st.title("🏦 Bank Management System")

menu = st.sidebar.selectbox(
    "Select Menu",
    [
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Show Details",
        "Update Details",
        "Delete Account"
    ]
)

# CREATE ACCOUNT
if menu == "Create Account":

    st.subheader("Create New Account")

    name = st.text_input("Enter Name")
    age = st.number_input("Enter Age", min_value=1, step=1)
    email = st.text_input("Enter Email")
    pin = st.text_input("Enter 4 Digit PIN", type="password")

    if st.button("Create Account"):

        result = Bank.create_account(
            name,
            age,
            email,
            pin
        )

        if result["status"]:

            st.success(result["message"])

            st.write("### Account Details")

            st.write(f"Name : {result['data']['name']}")
            st.write(f"Account Number : {result['data']['accountNo']}")
            st.write(f"Balance : ₹{result['data']['balance']}")

        else:
            st.error(result["message"])

# DEPOSIT
elif menu == "Deposit Money":

    st.subheader("Deposit Money")

    account_no = st.text_input("Enter Account Number")
    pin = st.text_input("Enter PIN", type="password")
    amount = st.number_input("Enter Amount", min_value=1)

    if st.button("Deposit"):

        result = Bank.deposit(
            account_no,
            pin,
            amount
        )

        if "Successfully" in result:
            st.success(result)
        else:
            st.error(result)

# WITHDRAW
elif menu == "Withdraw Money":

    st.subheader("Withdraw Money")

    account_no = st.text_input("Enter Account Number")
    pin = st.text_input("Enter PIN", type="password")
    amount = st.number_input("Enter Amount", min_value=1)

    if st.button("Withdraw"):

        result = Bank.withdraw(
            account_no,
            pin,
            amount
        )

        if "Successfully" in result:
            st.success(result)
        else:
            st.error(result)

# SHOW DETAILS
elif menu == "Show Details":

    st.subheader("Show Account Details")

    account_no = st.text_input("Enter Account Number")
    pin = st.text_input("Enter PIN", type="password")

    if st.button("Show Details"):

        user = Bank.find_user(
            account_no,
            pin
        )

        if user:

            st.success("Account Found")

            st.write(f"### Name : {user['name']}")
            st.write(f"Email : {user['email']}")
            st.write(f"Age : {user['age']}")
            st.write(f"Balance : ₹{user['balance']}")

        else:
            st.error("Invalid Account Details")

# UPDATE DETAILS
elif menu == "Update Details":

    st.subheader("Update Account Details")

    account_no = st.text_input("Enter Account Number")
    pin = st.text_input("Enter PIN", type="password")

    new_name = st.text_input("Enter New Name")
    new_email = st.text_input("Enter New Email")

    if st.button("Update"):

        result = Bank.update_user(
            account_no,
            pin,
            new_name,
            new_email
        )

        if "Successfully" in result:
            st.success(result)
        else:
            st.error(result)

# DELETE ACCOUNT
elif menu == "Delete Account":

    st.subheader("Delete Account")

    account_no = st.text_input("Enter Account Number")
    pin = st.text_input("Enter PIN", type="password")

    warning = st.checkbox("I confirm deleting this account")

    if st.button("Delete Account"):

        if warning:

            result = Bank.delete_account(
                account_no,
                pin
            )

            if "Successfully" in result:
                st.success(result)
            else:
                st.error(result)

        else:
            st.warning("Please confirm deletion")
            