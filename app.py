import streamlit as st
from bank import Bank


# ---------------------------------
# Page configuration
# ---------------------------------

st.set_page_config(
    page_title="Streamlit Bank",
    page_icon="🏦",
    layout="centered"
)


# ---------------------------------
# Bank object
# ---------------------------------

bank = Bank()


# ---------------------------------
# Title
# ---------------------------------

st.title("🏦 Welcome to Streamlit Bank")
st.write("Manage your bank account easily.")


# ---------------------------------
# Sidebar menu
# ---------------------------------

menu = st.sidebar.selectbox(
    "Select Operation",
    [
        "Create Account",
        "Deposit Money",
        "Withdraw Money",
        "Show Details",
        "Update Details",
        "Delete Account"
    ]
)


# =====================================================
# CREATE ACCOUNT
# =====================================================

if menu == "Create Account":

    st.header("📝 Create New Account")

    with st.form("create_account_form"):

        name = st.text_input("Full Name")

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=120,
            step=1
        )

        email = st.text_input("Email")

        pin = st.text_input(
            "4 Digit PIN",
            type="password",
            max_chars=4
        )

        submitted = st.form_submit_button(
            "Create Account"
        )

        if submitted:

            if not name:
                st.error("Please enter your name.")

            elif not email:
                st.error("Please enter your email.")

            elif not pin:
                st.error("Please enter your PIN.")

            else:

                try:
                    pin_value = int(pin)

                    success, result = bank.create_account(
                        name,
                        age,
                        email,
                        pin_value
                    )

                    if success:

                        st.success(
                            "Account created successfully!"
                        )

                        st.info(
                            f"Your Account Number: "
                            f"{result['account_number']}"
                        )

                        st.write(
                            f"**Name:** {result['name']}"
                        )

                        st.write(
                            f"**Email:** {result['email']}"
                        )

                        st.write(
                            f"**Balance:** ₹{result['balance']}"
                        )

                    else:
                        st.error(result)

                except ValueError:
                    st.error("PIN must contain only digits.")


# =====================================================
# DEPOSIT
# =====================================================

elif menu == "Deposit Money":

    st.header("💰 Deposit Money")

    with st.form("deposit_form"):

        account_number = st.text_input(
            "Account Number"
        )

        pin = st.text_input(
            "PIN",
            type="password",
            max_chars=4
        )

        amount = st.number_input(
            "Deposit Amount",
            min_value=0,
            step=100
        )

        submitted = st.form_submit_button(
            "Deposit Money"
        )

        if submitted:

            try:

                success, result = bank.deposit_money(
                    account_number,
                    int(pin),
                    amount
                )

                if success:
                    st.success(
                        "Money deposited successfully!"
                    )

                    st.metric(
                        "Current Balance",
                        f"₹{result}"
                    )

                else:
                    st.error(result)

            except ValueError:
                st.error("PIN must contain only digits.")


# =====================================================
# WITHDRAW
# =====================================================

elif menu == "Withdraw Money":

    st.header("💸 Withdraw Money")

    with st.form("withdraw_form"):

        account_number = st.text_input(
            "Account Number"
        )

        pin = st.text_input(
            "PIN",
            type="password",
            max_chars=4
        )

        amount = st.number_input(
            "Withdrawal Amount",
            min_value=0,
            step=100
        )

        submitted = st.form_submit_button(
            "Withdraw Money"
        )

        if submitted:

            try:

                success, result = bank.withdraw_money(
                    account_number,
                    int(pin),
                    amount
                )

                if success:

                    st.success(
                        "Money withdrawn successfully!"
                    )

                    st.metric(
                        "Remaining Balance",
                        f"₹{result}"
                    )

                else:
                    st.error(result)

            except ValueError:
                st.error("PIN must contain only digits.")


# =====================================================
# SHOW DETAILS
# =====================================================

elif menu == "Show Details":

    st.header("👤 Account Details")

    with st.form("details_form"):

        account_number = st.text_input(
            "Account Number"
        )

        pin = st.text_input(
            "PIN",
            type="password"
        )

        submitted = st.form_submit_button(
            "Show Details"
        )

        if submitted:

            try:

                account = bank.get_details(
                    account_number,
                    int(pin)
                )

                if account:

                    st.success("Account found!")

                    st.write(
                        f"**Name:** {account['name']}"
                    )

                    st.write(
                        f"**Age:** {account['age']}"
                    )

                    st.write(
                        f"**Email:** {account['email']}"
                    )

                    st.write(
                        f"**Account Number:** "
                        f"{account['account_number']}"
                    )

                    st.metric(
                        "Balance",
                        f"₹{account['balance']}"
                    )

                else:
                    st.error(
                        "Invalid account number or PIN."
                    )

            except ValueError:
                st.error("PIN must contain only digits.")


# =====================================================
# UPDATE DETAILS
# =====================================================

elif menu == "Update Details":

    st.header("✏️ Update Account Details")

    with st.form("update_form"):

        account_number = st.text_input(
            "Account Number"
        )

        current_pin = st.text_input(
            "Current PIN",
            type="password"
        )

        st.subheader("New Details")

        name = st.text_input(
            "New Name",
            placeholder="Leave empty to keep old name"
        )

        email = st.text_input(
            "New Email",
            placeholder="Leave empty to keep old email"
        )

        new_pin = st.text_input(
            "New PIN",
            type="password",
            max_chars=4,
            placeholder="Leave empty to keep old PIN"
        )

        submitted = st.form_submit_button(
            "Update Details"
        )

        if submitted:

            try:

                success, result = bank.update_account(
                    account_number,
                    int(current_pin),
                    name,
                    email,
                    new_pin
                )

                if success:
                    st.success(
                        "Account details updated successfully!"
                    )

                else:
                    st.error(result)

            except ValueError:
                st.error(
                    "Current PIN must contain only digits."
                )


# =====================================================
# DELETE ACCOUNT
# =====================================================

elif menu == "Delete Account":

    st.header("🗑️ Delete Account")

    st.warning(
        "⚠️ Deleting your account cannot be undone."
    )

    with st.form("delete_form"):

        account_number = st.text_input(
            "Account Number"
        )

        pin = st.text_input(
            "PIN",
            type="password"
        )

        confirm = st.checkbox(
            "I understand that my account will be permanently deleted."
        )

        submitted = st.form_submit_button(
            "Delete Account"
        )

        if submitted:

            if not confirm:

                st.error(
                    "Please confirm account deletion."
                )

            else:

                try:

                    success, result = bank.delete_account(
                        account_number,
                        int(pin)
                    )

                    if success:
                        st.success(result)

                    else:
                        st.error(result)

                except ValueError:
                    st.error(
                        "PIN must contain only digits."
                    )