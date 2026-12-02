import streamlit as st
import json
import os
import hashlib
import pandas as pd
from datetime import date, datetime

# =========================================================
# CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Student Expense Tracker",
    page_icon="🎓",
    layout="wide"
)

USERS_FILE = "users.json"






CATEGORIES = [
    "🍔 Food",
    "🚌 Transport",
    "📚 Education",
    "🎮 Entertainment",
    "🛍️ Shopping",
    "📱 Recharge",
    "🏠 Hostel",
    "💳 Other"
]




# =========================================================
# USER FUNCTIONS
# =========================================================

def hash_password(password):
    return hashlib.sha256(
        password.encode()
    ).hexdigest()


def load_users():

    if os.path.exists(USERS_FILE):

        try:
            with open(USERS_FILE, "r") as file:
                return json.load(file)

        except json.JSONDecodeError:
            return {}

    return {}


def save_users(users):

    with open(USERS_FILE, "w") as file:
        json.dump(users, file, indent=4)


def register_user(username, password):

    users = load_users()

    username = username.strip().lower()

    if username in users:
        return False, "Username already exists."

    users[username] = {
        "password": hash_password(password),
        "budget": 5000,
        "expenses": []
    }

    save_users(users)

    return True, "Account created successfully!"


def login_user(username, password):

    users = load_users()

    username = username.strip().lower()

    if username not in users:
        return False

    stored_password = users[username]["password"]

    return stored_password == hash_password(password)


# =========================================================
# SESSION STATE
# =========================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""


# =========================================================
# LOGIN / REGISTER PAGE
# =========================================================

if not st.session_state.logged_in:

    st.markdown(
        "<h1 style='text-align:center;'>🎓 Student Expense Tracker</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;'>"
        "Smart money management for students 💰"
        "</p>",
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        login_tab, register_tab = st.tabs(
            ["🔐 Login", "📝 Create Account"]
        )

        # =================================================
        # LOGIN
        # =================================================

        with login_tab:

            st.subheader("Welcome Back 👋")

            username = st.text_input(
                "Username",
                key="login_username"
            )

            password = st.text_input(
                "Password",
                type="password",
                key="login_password"
            )

            if st.button(
                "🔐 Login",
                use_container_width=True
            ):

                if username.strip() == "" or password == "":

                    st.error(
                        "Please enter username and password."
                    )

                elif login_user(username, password):

                    st.session_state.logged_in = True
                    st.session_state.username = username.strip().lower()

                    st.success(
                        "Login successful! 🎉"
                    )

                    st.rerun()

                else:

                    st.error(
                        "❌ Invalid username or password."
                    )

        # =================================================
        # REGISTER
        # =================================================

        with register_tab:

            st.subheader("Create Your Account 📝")

            new_username = st.text_input(
                "Choose Username",
                key="register_username"
            )

            new_password = st.text_input(
                "Create Password",
                type="password",
                key="register_password"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password",
                key="confirm_password"
            )

            if st.button(
                "📝 Create Account",
                use_container_width=True
            ):

                if new_username.strip() == "":
                    st.error("Please enter a username.")

                elif len(new_password) < 4:
                    st.error(
                        "Password should contain at least 4 characters."
                    )

                elif new_password != confirm_password:
                    st.error(
                        "Passwords do not match."
                    )

                else:

                    success, message = register_user(
                        new_username,
                        new_password
                    )

                    if success:

                        st.success(
                            "✅ Account created! You can now login."
                        )

                    else:

                        st.error(
                            f"❌ {message}"
                        )

    # Stop the rest of the application
    st.stop()


# =========================================================
# CURRENT USER DATA
# =========================================================

users = load_users()

current_user = st.session_state.username

if current_user not in users:

    st.session_state.logged_in = False
    st.session_state.username = ""

    st.rerun()


user_data = users[current_user]


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.markdown(
    """
    <h1 style="text-align:center;">
        🎓
    </h1>

    <h2 style="text-align:center;">
        Student Tracker
    </h2>

    <p style="text-align:center;">
        Smart money management 💰
    </p>
    """,
    unsafe_allow_html=True
)

st.sidebar.divider()

st.sidebar.success(
    f"👋 Welcome, {current_user}"
)

page = st.sidebar.radio(
    "Go to",
    [
        "🏠 Dashboard",
        "➕ Add Expense",
        "📋 Expense History",
        "📊 Analytics",
        "⚙️ Settings"
    ]
)

st.sidebar.divider()

if st.sidebar.button(
    "🚪 Logout",
    use_container_width=True
):

    st.session_state.logged_in = False
    st.session_state.username = ""

    st.rerun()


# =========================================================
# DASHBOARD
# =========================================================

if page == "🏠 Dashboard":

    st.title("🎓 Student Expense Tracker")

    st.markdown(
        f"""
        ### Welcome back, {current_user}! 👋

        Keep track of your college spending,
        manage your budget, and build better money habits.
        """
    )

    st.divider()

    selected_month = st.date_input(
        "📅 Select Month",
        value=date.today()
    )

    selected_year = selected_month.year
    selected_month_number = selected_month.month

    monthly_expenses = []

    for expense in user_data["expenses"]:

        try:

            expense_date = datetime.strptime(
                expense["date"],
                "%Y-%m-%d"
            ).date()

        except:

            continue

        if (
            expense_date.year == selected_year
            and expense_date.month == selected_month_number
        ):

            monthly_expenses.append(expense)

    total_spent = sum(
        expense["amount"]
        for expense in monthly_expenses
    )

    remaining = user_data["budget"] - total_spent

    # =====================================================
    # DASHBOARD CARDS
    # =====================================================

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "💰 Monthly Budget",
            f"₹{user_data['budget']:,.2f}"
        )

    with col2:

        st.metric(
            "💸 This Month",
            f"₹{total_spent:,.2f}"
        )

    with col3:

        st.metric(
            "🟢 Remaining",
            f"₹{remaining:,.2f}"
        )

    st.divider()

    # =====================================================
    # INSIGHT
    # =====================================================

    if monthly_expenses:

        average_expense = (
            total_spent / len(monthly_expenses)
        )

        st.info(
            f"💡 Your average expense this month is "
            f"**₹{average_expense:,.2f}**."
        )

    else:

        st.info(
            "💡 Start adding your college expenses "
            "to see useful spending insights."
        )

    st.divider()

    # =====================================================
    # BUDGET USAGE
    # =====================================================

    st.subheader("📊 Budget Usage")

    if user_data["budget"] > 0:

        percentage = total_spent / user_data["budget"]

        st.progress(
            min(percentage, 1.0)
        )

        st.write(
            f"You have used **{percentage * 100:.1f}%** "
            "of your monthly budget."
        )

        if percentage >= 1:

            st.error(
                "🚨 You have exceeded your monthly budget!"
            )

        elif percentage >= 0.8:

            st.warning(
                "⚠️ You are close to your monthly budget!"
            )

        else:

            st.success(
                "🎉 You're managing your budget well!"
            )

    st.divider()

    # =====================================================
    # MONTHLY EXPENSES
    # =====================================================

    st.subheader(
        f"🧾 Expenses for "
        f"{selected_month.strftime('%B %Y')}"
    )

    if monthly_expenses:

        for expense in reversed(monthly_expenses):

            st.write(
                f"**{expense['name']}** — "
                f"₹{expense['amount']:,.2f} — "
                f"{expense['category']} — "
                f"{expense['date']}"
            )

    else:

        st.info(
            "No expenses recorded for this month."
        )


# =========================================================
# ADD EXPENSE
# =========================================================

elif page == "➕ Add Expense":

    st.title("➕ Add New Expense")

    st.markdown(
        "Record your college spending below."
    )

    name = st.text_input(
        "Expense Name",
        placeholder="Example: College Canteen"
    )

    amount = st.number_input(
        "Amount (₹)",
        min_value=0.0,
        step=10.0
    )

    category = st.selectbox(
        "Category",
        CATEGORIES
    )

    expense_date = st.date_input(
        "📅 Expense Date",
        value=date.today()
    )

    if st.button(
        "➕ Add Expense",
        use_container_width=True
    ):

        if name.strip() == "":

            st.error(
                "Please enter an expense name."
            )

        elif amount <= 0:

            st.error(
                "Please enter a valid amount."
            )

        else:

            new_expense = {
                "name": name.strip(),
                "amount": amount,
                "category": category,
                "date": str(expense_date)
            }

            user_data["expenses"].append(
                new_expense
            )

            users[current_user] = user_data

            save_users(users)

            st.success(
                f"✅ {name} — ₹{amount:.2f} added successfully!"
            )

            st.rerun()


# =========================================================
# EXPENSE HISTORY
# =========================================================

elif page == "📋 Expense History":

    st.title("📋 Expense History")

    if not user_data["expenses"]:

        st.info(
            "No expenses recorded yet."
        )

    else:

        table_data = []

        for i, expense in enumerate(
            user_data["expenses"],
            start=1
        ):

            table_data.append({
                "No.": i,
                "Expense": expense["name"],
                "Amount": expense["amount"],
                "Category": expense["category"],
                "Date": expense.get(
                    "date",
                    "Unknown"
                )
            })

        df = pd.DataFrame(table_data)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # =================================================
        # EXPORT
        # =================================================

        st.subheader(
            "📥 Export Your Expenses"
        )

        csv_data = df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="📥 Download Expenses as CSV",
            data=csv_data,
            file_name=f"{current_user}_expenses.csv",
            mime="text/csv"
        )

        st.divider()

        # =================================================
        # EDIT / DELETE
        # =================================================

        st.subheader(
            "✏️ Manage Expenses"
        )

        for i, expense in enumerate(
            user_data["expenses"]
        ):

            with st.expander(
                f"{i + 1}. {expense['name']} — "
                f"₹{expense['amount']:,.2f}"
            ):

                new_name = st.text_input(
                    "Expense Name",
                    value=expense["name"],
                    key=f"name_{i}"
                )

                new_amount = st.number_input(
                    "Amount (₹)",
                    min_value=0.0,
                    value=float(expense["amount"]),
                    step=10.0,
                    key=f"amount_{i}"
                )

                new_category = st.selectbox(
                    "Category",
                    CATEGORIES,
                    index=(
                        CATEGORIES.index(
                            expense["category"]
                        )
                        if expense["category"]
                        in CATEGORIES
                        else 0
                    ),
                    key=f"category_{i}"
                )

                try:

                    current_date = datetime.strptime(
                        expense.get(
                            "date",
                            str(date.today())
                        ),
                        "%Y-%m-%d"
                    ).date()

                except:

                    current_date = date.today()

                new_date = st.date_input(
                    "📅 Date",
                    value=current_date,
                    key=f"date_{i}"
                )

                col1, col2 = st.columns(2)

                with col1:

                    if st.button(
                        "💾 Save Changes",
                        key=f"save_{i}"
                    ):

                        if new_name.strip() == "":

                            st.error(
                                "Expense name cannot be empty."
                            )

                        elif new_amount <= 0:

                            st.error(
                                "Amount must be greater than 0."
                            )

                        else:

                            user_data["expenses"][i][
                                "name"
                            ] = new_name.strip()

                            user_data["expenses"][i][
                                "amount"
                            ] = new_amount

                            user_data["expenses"][i][
                                "category"
                            ] = new_category

                            user_data["expenses"][i][
                                "date"
                            ] = str(new_date)

                            users[current_user] = user_data

                            save_users(users)

                            st.success(
                                "✅ Expense updated!"
                            )

                            st.rerun()

                with col2:

                    if st.button(
                        "🗑️ Delete Expense",
                        key=f"delete_{i}"
                    ):

                        user_data["expenses"].pop(i)

                        users[current_user] = user_data

                        save_users(users)

                        st.success(
                            "🗑️ Expense deleted!"
                        )

                        st.rerun()


# =========================================================
# ANALYTICS
# =========================================================

elif page == "📊 Analytics":

    st.title("📊 Monthly Spending Analytics")

    if not user_data["expenses"]:

        st.info(
            "Add some expenses first to see your analytics."
        )

    else:

        selected_month = st.date_input(
            "📅 Select Month",
            value=date.today()
        )

        selected_year = selected_month.year
        selected_month_number = selected_month.month

        monthly_expenses = []

        for expense in user_data["expenses"]:

            try:

                expense_date = datetime.strptime(
                    expense["date"],
                    "%Y-%m-%d"
                ).date()

            except:

                continue

            if (
                expense_date.year == selected_year
                and expense_date.month == selected_month_number
            ):

                monthly_expenses.append(expense)

        total_spent = sum(
            expense["amount"]
            for expense in monthly_expenses
        )

        st.subheader(
            f"📅 {selected_month.strftime('%B %Y')}"
        )

        st.metric(
            "💸 Total Spent",
            f"₹{total_spent:,.2f}"
        )

        st.divider()

        if monthly_expenses:

            category_totals = {}

            for expense in monthly_expenses:

                category = expense["category"]

                category_totals[category] = (
                    category_totals.get(category, 0)
                    + expense["amount"]
                )

            st.subheader(
                "💰 Spending by Category"
            )

            columns = st.columns(4)

            for index, (
                category,
                amount
            ) in enumerate(
                category_totals.items()
            ):

                with columns[index % 4]:

                    st.metric(
                        category,
                        f"₹{amount:,.2f}"
                    )

            st.divider()

            st.subheader(
                "📊 Category-wise Spending"
            )

            chart_data = pd.DataFrame(
                {
                    "Category":
                        list(category_totals.keys()),

                    "Amount":
                        list(category_totals.values())
                }
            )

            chart_data = chart_data.set_index(
                "Category"
            )

            st.bar_chart(
                chart_data
            )

            st.divider()

            highest_category = max(
                category_totals,
                key=category_totals.get
            )

            highest_amount = category_totals[
                highest_category
            ]

            st.subheader(
                "🏆 Spending Insight"
            )

            st.success(
                f"Your highest spending category "
                f"this month is **{highest_category}** "
                f"with **₹{highest_amount:,.2f}**."
            )

            st.info(
                f"🧾 You made **{len(monthly_expenses)} "
                f"expenses** in "
                f"**{selected_month.strftime('%B %Y')}**."
            )

        else:

            st.info(
                f"No expenses recorded for "
                f"{selected_month.strftime('%B %Y')}."
            )


# =========================================================
# SETTINGS
# =========================================================

elif page == "⚙️ Settings":

    st.title("⚙️ Account Settings")

    st.subheader("👤 Your Account")

    st.write(
        f"**Username:** {current_user}"
    )

    st.divider()

    st.subheader("💰 Monthly Budget")

    new_budget = st.number_input(
        "Set your monthly budget (₹)",
        min_value=0.0,
        value=float(user_data["budget"]),
        step=500.0
    )

    if st.button(
        "💾 Save Budget"
    ):

        user_data["budget"] = new_budget

        users[current_user] = user_data

        save_users(users)

        st.success(
            "✅ Monthly budget updated!"
        )

        st.rerun()