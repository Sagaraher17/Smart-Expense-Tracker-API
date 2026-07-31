import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

# -----------------------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------------------

st.set_page_config(
    page_title="Expense Tracker Dashboard",
    page_icon="💰",
    layout="wide"
)

# -----------------------------------------------------
# CUSTOM CSS
# -----------------------------------------------------

st.markdown("""
<style>

.main{
    background-color:#f8fafc;
}

h1{
    color:#0f172a;
}

div[data-testid="metric-container"]{
    background:white;
    padding:18px;
    border-radius:12px;
    border:1px solid #dbeafe;
    box-shadow:0 2px 8px rgba(0,0,0,0.08);
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------
# LOAD DATA
# -----------------------------------------------------

@st.cache_data
def load_data():
    df = pd.read_csv("data/cleaned_expenses.csv")

    df["Date"] = pd.to_datetime(
        df["Date"],
        format="mixed",
        errors="coerce"
    )

    return df

df = load_data()

# -----------------------------------------------------
# PAGE TITLE
# -----------------------------------------------------

st.title("💰 Expense Tracker Dashboard")
st.caption("Analyze your income and expenses with interactive reports.")

st.divider()

# -----------------------------------------------------
# KPIs (Always Show Complete Dataset)
# -----------------------------------------------------

income_df = df[df["Type"] == "Income"]
expense_df = df[df["Type"] == "Expense"]

total_income = income_df["Amount"].sum()
total_expense = expense_df["Amount"].sum()
savings = total_income - total_expense

transactions = len(df)

c1,c2,c3,c4 = st.columns(4)

c1.metric(
    "💰 Total Income",
    f"₹{total_income:,.0f}"
)

c2.metric(
    "💸 Total Expense",
    f"₹{total_expense:,.0f}"
)

c3.metric(
    "🏦 Savings",
    f"₹{savings:,.0f}"
)

c4.metric(
    "🧾 Transactions",
    transactions
)

st.divider()

# -----------------------------------------------------
# SIDEBAR
# -----------------------------------------------------

st.sidebar.header("🔎 Filters")

categories = sorted(df["Category"].unique())

selected_categories = st.sidebar.multiselect(
    "Category",
    categories,
    default=[]
)

payment_methods = sorted(df["PaymentMethod"].unique())

selected_payment = st.sidebar.multiselect(
    "Payment Method",
    payment_methods,
    default=[]
)

transaction_type = st.sidebar.selectbox(
    "Transaction Type",
    [
        "All",
        "Income",
        "Expense"
    ]
)

start_date = st.sidebar.date_input(
    "Start Date",
    df["Date"].min()
)

end_date = st.sidebar.date_input(
    "End Date",
    df["Date"].max()
)

search_text = st.sidebar.text_input(
    "Search Description"
)

# -----------------------------------------------------
# CHECK FILTERS
# -----------------------------------------------------

filters_selected = any([
    selected_categories,
    selected_payment,
    transaction_type != "All",
    search_text
])


# =====================================================
# ADD NEW EXPENSE
# =====================================================

st.sidebar.markdown("---")
st.sidebar.subheader("➕ Add New Expense")

with st.sidebar.form("add_expense_form"):

    title = st.text_input("Title")

    amount = st.number_input(
        "Amount",
        min_value=1.0
    )

    category = st.selectbox(
        "Category",
        sorted(df["Category"].unique())
    )

    payment = st.selectbox(
        "Payment Method",
        sorted(df["PaymentMethod"].unique())
    )

    expense_date = st.date_input("Expense Date")

    add_btn = st.form_submit_button("Add Expense")

    if add_btn:

        # Create ID if it doesn't exist
        if "ID" not in df.columns:
            df.insert(0, "ID", range(1, len(df) + 1))

        next_id = df["ID"].max() + 1

        new_expense = {
            "ID": next_id,
            "Date": expense_date.strftime("%Y-%m-%d"),
            "Category": category,
            "Description": title,
            "Amount": amount,
            "PaymentMethod": payment,
            "Type": "Expense",
            "Month": expense_date.strftime("%B"),
            "Day": expense_date.day,
            "Weekday": expense_date.strftime("%A")
        }

        df = pd.concat(
            [df, pd.DataFrame([new_expense])],
            ignore_index=True
        )

        df.to_csv(
            "data/cleaned_expenses.csv",
            index=False
        )

        st.sidebar.success("Expense Added Successfully!")

        st.rerun()

# -----------------------------------------------------
# APPLY FILTERS
# -----------------------------------------------------

filtered_df = df.copy()

if filters_selected:

    if selected_categories:
        filtered_df = filtered_df[
            filtered_df["Category"].isin(selected_categories)
        ]

    if selected_payment:
        filtered_df = filtered_df[
            filtered_df["PaymentMethod"].isin(selected_payment)
        ]

    if transaction_type != "All":
        filtered_df = filtered_df[
            filtered_df["Type"] == transaction_type
        ]

    filtered_df = filtered_df[
        (filtered_df["Date"] >= pd.to_datetime(start_date)) &
        (filtered_df["Date"] <= pd.to_datetime(end_date))
    ]

    if search_text:
        filtered_df = filtered_df[
            filtered_df["Description"]
            .str.contains(search_text, case=False)
        ]


# =====================================================
# DASHBOARD VISUALIZATIONS
# =====================================================

st.divider()
st.header("📊 Dashboard Visualizations")

if not filters_selected:

    st.info(
        "👈 No filters selected.\n\n"
        "Please select one or more filters from the sidebar to view charts."
    )

elif filtered_df.empty:

    st.warning("No data available for the selected filters.")

else:

    expense_filtered = filtered_df[
        filtered_df["Type"] == "Expense"
    ]

    if expense_filtered.empty:

        st.warning("No expense records found.")

    else:

        col1, col2 = st.columns(2)

        # ==========================================
        # BAR CHART
        # ==========================================

        with col1:

            st.subheader("📊 Category-wise Spending")

            category_total = (
                expense_filtered
                .groupby("Category")["Amount"]
                .sum()
                .reset_index()
            )

            fig = px.bar(
                category_total,
                x="Category",
                y="Amount",
                text="Amount",
                title="Expense by Category"
            )

            fig.update_layout(
                height=450
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        # ==========================================
        # PIE CHART
        # ==========================================

        with col2:

            st.subheader("🥧 Expense Distribution")

            fig2 = px.pie(
                category_total,
                names="Category",
                values="Amount",
                hole=0.45
            )

            fig2.update_layout(
                height=450
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

        st.divider()

        # ==========================================
        # MONTHLY TREND
        # ==========================================

        col3, col4 = st.columns(2)

        with col3:

            st.subheader("📈 Monthly Trend")

            monthly = (
                expense_filtered
                .groupby("Month")["Amount"]
                .sum()
                .reset_index()
            )

            fig3 = px.line(
                monthly,
                x="Month",
                y="Amount",
                markers=True
            )

            fig3.update_layout(
                height=420
            )

            st.plotly_chart(
                fig3,
                use_container_width=True
            )

        # ==========================================
        # PAYMENT METHOD
        # ==========================================

        with col4:

            st.subheader("💳 Payment Method")

            payment = (
                expense_filtered
                .groupby("PaymentMethod")["Amount"]
                .sum()
                .reset_index()
            )

            fig4 = px.bar(
                payment,
                x="PaymentMethod",
                y="Amount",
                text="Amount"
            )

            fig4.update_layout(
                height=420
            )

            st.plotly_chart(
                fig4,
                use_container_width=True
            )

# =====================================================
# PROJECT SUMMARY
# =====================================================

st.divider()

st.header("📌 Project Summary")

c1, c2, c3 = st.columns(3)

c1.metric(
    "Total Categories",
    df["Category"].nunique()
)

c2.metric(
    "Payment Methods",
    df["PaymentMethod"].nunique()
)

c3.metric(
    "Dataset Size",
    len(df)
)

st.divider()

st.caption(
    "Expense Tracker Dashboard | Developed using Python, Pandas, Streamlit & Plotly"
)            

# =====================================================
# DELETE EXPENSE
# =====================================================

st.divider()
st.header("🗑 Delete Expense")

# Create ID column automatically if missing
if "ID" not in df.columns:
    df.insert(0, "ID", range(1, len(df) + 1))
    df.to_csv("data/cleaned_expenses.csv", index=False)

expense_data = df[df["Type"] == "Expense"]

if expense_data.empty:

    st.info("No expense records found.")

else:

    selected_id = st.selectbox(
        "Select Expense ID",
        expense_data["ID"]
    )

    selected_row = expense_data[
        expense_data["ID"] == selected_id
    ].iloc[0]

    st.write("### Expense Details")

    st.write(f"**Title:** {selected_row['Description']}")
    st.write(f"**Category:** {selected_row['Category']}")
    st.write(f"**Amount:** ₹{selected_row['Amount']}")
    st.write(f"**Date:** {selected_row['Date']}")

    confirm = st.checkbox("Confirm deletion")

    if st.button("Delete Expense"):

        if confirm:

            df = df[df["ID"] != selected_id]

            df.to_csv(
                "data/cleaned_expenses.csv",
                index=False
            )

            st.success("Expense deleted successfully!")

            st.rerun()

        else:

            st.warning("Please confirm deletion.")