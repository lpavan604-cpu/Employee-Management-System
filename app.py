
import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Employee Management System",
    page_icon="👨‍💼",
    layout="wide"
)

FILE = "employees.csv"

# Load employee data
if os.path.exists(FILE):
    df = pd.read_csv(FILE)
else:
    df = pd.DataFrame(
        columns=["ID", "Name", "Department", "Salary"]
    )

st.title("👨‍💼 Employee Management System")
st.write("Manage employee details using Python and Streamlit.")

# Sidebar menu
menu = st.sidebar.selectbox(
    "Select Option",
    ["Dashboard", "Add Employee", "View Employees",
     "Search Employee", "Delete Employee"]
)

# Dashboard
if menu == "Dashboard":

    st.header("Employee Dashboard")

    total_employees = len(df)

    average_salary = (
        df["Salary"].mean() if total_employees > 0 else 0
    )

    col1, col2 = st.columns(2)

    col1.metric("Total Employees", total_employees)
    col2.metric("Average Salary", f"₹{average_salary:,.2f}")

    if not df.empty:
        st.subheader("Department-wise Employees")

        department_count = df["Department"].value_counts()

        st.bar_chart(department_count)

        st.subheader("Employee Records")
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No employee records available yet.")

# Add employee
elif menu == "Add Employee":

    st.header("Add New Employee")

    with st.form("employee_form"):

        emp_id = st.text_input("Employee ID")
        name = st.text_input("Employee Name")

        department = st.selectbox(
            "Department",
            ["IT", "HR", "Finance", "Sales", "Marketing"]
        )

        salary = st.number_input(
            "Monthly Salary",
            min_value=0,
            step=1000
        )

        submit = st.form_submit_button("Add Employee")

        if submit:

            if not emp_id.strip() or not name.strip():
                st.error("Please enter Employee ID and Name.")

            elif emp_id in df["ID"].astype(str).values:
                st.error("Employee ID already exists.")

            else:
                new_employee = pd.DataFrame([{
                    "ID": emp_id,
                    "Name": name,
                    "Department": department,
                    "Salary": salary
                }])

                df = pd.concat(
                    [df, new_employee],
                    ignore_index=True
                )

                df.to_csv(FILE, index=False)

                st.success("Employee added successfully!")

# View employees
elif menu == "View Employees":

    st.header("All Employee Records")

    if not df.empty:
        st.dataframe(df, use_container_width=True)

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Employee CSV",
            csv_data,
            "employees.csv",
            "text/csv"
        )
    else:
        st.warning("No employee records found.")

# Search employee
elif menu == "Search Employee":

    st.header("Search Employee")

    search_name = st.text_input("Enter Employee Name")

    if search_name:
        result = df[
            df["Name"].astype(str).str.contains(
                search_name,
                case=False,
                na=False
            )
        ]

        if not result.empty:
            st.dataframe(result, use_container_width=True)
        else:
            st.warning("Employee not found.")

# Delete employee
elif menu == "Delete Employee":

    st.header("Delete Employee")

    if not df.empty:

        emp_ids = df["ID"].astype(str).tolist()

        selected_id = st.selectbox(
            "Select Employee ID",
            emp_ids
        )

        if st.button("Delete Employee", type="primary"):

            df = df[
                df["ID"].astype(str) != selected_id
            ]

            df.to_csv(FILE, index=False)

            st.success("Employee deleted successfully!")

    else:
        st.info("No employee records available.")

