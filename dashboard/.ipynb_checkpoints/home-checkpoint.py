import streamlit as st
import plotly.express as px

from utils.database import get_connection

from components.recommendation_cards import render_recommendation_cards

def show():

    st.markdown("""
    <div style="
    background: linear-gradient(90deg,#004e92,#000428);
    padding:25px;
    border-radius:12px;
    color:white;
    ">
    
    <h1>🎓 CohortIQ</h1>
    
    <h4>Student Lifecycle Analytics & Management Decision Support System</h4>
    
    <p>
    Admission → Academics → Placement Analytics
    </p>
    
    </div>
    """, unsafe_allow_html=True)
    
    st.write("")

    conn = get_connection()

    # =====================================
    # SIDEBAR FILTERS
    # =====================================

    st.sidebar.header("Dashboard Filters")
    st.sidebar.title("🎓 CohortIQ")
    st.sidebar.caption("Executive Dashboard")
    branches = conn.execute("""
        SELECT DISTINCT branch
        FROM student_lifecycle
        ORDER BY branch
    """).fetchdf()["branch"].tolist()

    selected_branch = st.sidebar.selectbox(
        "Branch",
        ["All"] + branches
    )

    # =====================================
    # FILTER CONDITION
    # =====================================

    where_clause = ""

    if selected_branch != "All":
        where_clause = f"WHERE branch = '{selected_branch}'"

    # =====================================
    # KPI SECTION
    # =====================================

    kpi = conn.execute(f"""

        SELECT

            COUNT(*) total_students,

            ROUND(AVG(cgpa),2) avg_cgpa,

            ROUND(AVG(attendance),2) avg_attendance,

            ROUND(AVG(package_lpa),2) average_package,

            ROUND(
                SUM(
                    CASE
                    WHEN placement_status='Placed'
                    THEN 1
                    ELSE 0
                    END
                ) * 100.0 / COUNT(*),2
            ) placement_percentage

        FROM student_lifecycle

        {where_clause}

    """).fetchdf()
    
    students = int(kpi["total_students"][0])
    placement = kpi["placement_percentage"][0]
    cgpa = kpi["avg_cgpa"][0]
    attendance = kpi["avg_attendance"][0]
    package = kpi["average_package"][0]
    
    c1, c2, c3, c4, c5 = st.columns(5)

    c1.metric("👨‍🎓 Students", f"{students:,}")
    c2.metric("🎯 Placement %", f"{placement}%")
    c3.metric("📚 Avg CGPA", cgpa)
    c4.metric("🏫 Attendance", f"{attendance}%")
    c5.metric("💰 Avg Package", f"{package} LPA")

    st.divider()

    # =====================================
    # EXECUTIVE SUMMARY
    # =====================================

    st.info(f"""
### Executive Summary

• Total Students : **{int(kpi.total_students[0])}**

• Placement Percentage : **{kpi.placement_percentage[0]} %**

• Average CGPA : **{kpi.avg_cgpa[0]}**

• Average Attendance : **{kpi.avg_attendance[0]} %**

• Average Package : **{kpi.average_package[0]} LPA**
""")

    # =====================================
    # BRANCH PERFORMANCE
    # =====================================

    df = conn.execute(f"""
        SELECT *
        FROM vw_branch_performance
        {where_clause}
        ORDER BY placement_percentage DESC
    """).fetchdf()

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            df,
            x="branch",
            y="placement_percentage",
            color="placement_percentage",
            title="Placement % by Branch"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig = px.bar(
            df,
            x="branch",
            y="avg_cgpa",
            color="avg_cgpa",
            title="Average CGPA by Branch"
        )

        st.plotly_chart(fig, use_container_width=True)

    col3, col4 = st.columns(2)

    with col3:

        fig = px.bar(
            df,
            x="branch",
            y="avg_package",
            color="avg_package",
            title="Average Package by Branch"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col4:

        companies = conn.execute(f"""
            SELECT

                company_name,

                COUNT(*) hires

            FROM student_lifecycle

            {where_clause}

            AND placement_status='Placed'

            GROUP BY company_name

            ORDER BY hires DESC

            LIMIT 10

        """.replace("WHERE", "WHERE") if where_clause else """

            SELECT

                company_name,

                COUNT(*) hires

            FROM student_lifecycle

            WHERE placement_status='Placed'

            GROUP BY company_name

            ORDER BY hires DESC

            LIMIT 10

        """).fetchdf()

        if len(companies):

            fig = px.pie(
                companies,
                names="company_name",
                values="hires",
                hole=0.45,
                title="Top Recruiters"
            )

            st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # =====================================
    # AT RISK STUDENTS
    # =====================================

    st.subheader("⚠ At-Risk Students")

    risk = conn.execute("""
        SELECT *
        FROM vw_at_risk_students
        LIMIT 20
    """).fetchdf()

    st.dataframe(
        risk,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # =====================================
    # MANAGEMENT RECOMMENDATIONS
    # =====================================

    st.subheader("🧠 Management Recommendations")

    rec = conn.execute("""
        SELECT *
        FROM vw_management_recommendations
    """).fetchdf()

    
    render_recommendation_cards(rec)
    
    
    conn.close()