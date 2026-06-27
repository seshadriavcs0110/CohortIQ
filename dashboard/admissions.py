import streamlit as st
import plotly.express as px
import pandas as pd

from utils.database import get_connection


def show():

    # ==========================================================
    # PAGE HEADER
    # ==========================================================

    st.markdown("""
    <div style="
    background: linear-gradient(90deg,#004e92,#000428);
    padding:20px;
    border-radius:12px;
    color:white;">

    <h1>🎓 Admissions Analytics Dashboard</h1>

    <p>
    Student Admissions | Intake | Demographics | Admission Quality
    </p>

    </div>
    """, unsafe_allow_html=True)

    conn = get_connection()

    # ==========================================================
    # SIDEBAR FILTERS
    # ==========================================================

    st.sidebar.header("Admissions Filters")

    branches = conn.execute("""
        SELECT DISTINCT branch
        FROM student_lifecycle
        ORDER BY branch
    """).fetchdf()["branch"].dropna().tolist()

    selected_branch = st.sidebar.selectbox(
        "Branch",
        ["All"] + branches
    )

    years = conn.execute("""
        SELECT DISTINCT admission_year
        FROM student_lifecycle
        ORDER BY admission_year
    """).fetchdf()["admission_year"].dropna().tolist()

    selected_year = st.sidebar.selectbox(
        "Admission Year",
        ["All"] + years
    )

    filters = []

    if selected_branch != "All":
        filters.append(f"branch='{selected_branch}'")

    if selected_year != "All":
        filters.append(f"admission_year='{selected_year}'")

    where_clause = ""

    if filters:
        where_clause = "WHERE " + " AND ".join(filters)

    # ==========================================================
    # KPI SECTION
    # ==========================================================

    kpi = conn.execute(f"""
        SELECT

            COUNT(*) total_students,

            ROUND(
                AVG(entrance_cut_off),2
            ) avg_cutoff,

            ROUND(
                AVG(CAST(twelfth_percentage AS DOUBLE)),2
            ) avg_xii,

            COUNT(DISTINCT district) districts,

            ROUND(
                SUM(admitted_seats)*100.0/
                NULLIF(SUM(sanctioned_seats),0),2
            ) seat_fill,

            SUM(first_generation) first_generation

        FROM student_lifecycle

        {where_clause}
    """).fetchdf()

    students = int(kpi["total_students"][0] or 0)
    seat_fill = kpi["seat_fill"][0]
    avg_cutoff = kpi["avg_cutoff"][0]
    avg_xii = kpi["avg_xii"][0]
    districts = int(kpi["districts"][0] or 0)
    first_gen = int(kpi["first_generation"][0] or 0)

    c1, c2, c3, c4, c5, c6 = st.columns(6)

    c1.metric("👨‍🎓 Admissions", f"{students:,}")
    c2.metric("🎯 Seat Fill %", f"{seat_fill}%")
    c3.metric("🏫 Avg Cut-off", avg_cutoff)
    c4.metric("📚 Avg XII %", avg_xii)
    c5.metric("🌍 Districts", districts)
    c6.metric("👨‍👩‍👧 First Gen", first_gen)

    st.divider()

    # ==========================================================
    # EXECUTIVE SUMMARY
    # ==========================================================

    st.info(f"""
### Executive Admission Summary

- **Total Admissions:** {students}
- **Seat Fill Rate:** {seat_fill}%
- **Average Entrance Cut-off:** {avg_cutoff}
- **Average XII Percentage:** {avg_xii}
- **District Coverage:** {districts}
- **First Generation Learners:** {first_gen}
""")

    # ==========================================================
    # GENDER DISTRIBUTION
    # ==========================================================

    gender = conn.execute(f"""
        SELECT

            gender,

            COUNT(*) students

        FROM student_lifecycle

        {where_clause}

        GROUP BY gender
    """).fetchdf()

    # ==========================================================
    # DISTRICT DISTRIBUTION
    # ==========================================================

    district = conn.execute(f"""
        SELECT

            district,

            COUNT(*) students

        FROM student_lifecycle

        {where_clause}

        GROUP BY district

        ORDER BY students DESC

        LIMIT 10
    """).fetchdf()

    left, right = st.columns(2)

    with left:

        fig = px.pie(
            gender,
            names="gender",
            values="students",
            hole=0.45,
            title="Gender Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:

        fig = px.bar(
            district,
            x="district",
            y="students",
            color="students",
            title="Top 10 Districts"
        )

        st.plotly_chart(fig, use_container_width=True)

    # ==========================================================
    # BRANCH ANALYSIS
    # ==========================================================

    branch_df = conn.execute(f"""
        SELECT

            branch,

            COUNT(*) students,

            ROUND(
                AVG(CAST(twelfth_percentage AS DOUBLE)),2
            ) avg_xii

        FROM student_lifecycle

        {where_clause}

        GROUP BY branch

        ORDER BY students DESC
    """).fetchdf()

    left, right = st.columns(2)

    with left:

        fig = px.bar(
            branch_df,
            x="branch",
            y="students",
            color="students",
            title="Admissions by Branch"
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:

        fig = px.bar(
            branch_df,
            x="branch",
            y="avg_xii",
            color="avg_xii",
            title="Average XII Percentage"
        )

        st.plotly_chart(fig, use_container_width=True)

    # ==========================================================
    # SEAT UTILIZATION
    # ==========================================================

    seat_df = conn.execute(f"""
        SELECT

            branch,

            MAX(sanctioned_seats) sanctioned,

            MAX(admitted_seats) admitted

        FROM student_lifecycle

        {where_clause}

        GROUP BY branch
    """).fetchdf()

    fig = px.bar(
        seat_df,
        x="branch",
        y=["sanctioned", "admitted"],
        barmode="group",
        title="Sanctioned vs Admitted Seats"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ==========================================================
    # ADMISSION TYPE
    # ==========================================================

    admission = conn.execute(f"""
        SELECT

            admission_type,

            COUNT(*) students

        FROM student_lifecycle

        {where_clause}

        GROUP BY admission_type
    """).fetchdf()

    fig = px.pie(
        admission,
        names="admission_type",
        values="students",
        hole=0.45,
        title="Admission Type Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ==========================================================
    # FIRST GENERATION STUDENTS
    # ==========================================================

    fg = conn.execute(f"""
        SELECT

            CASE
                WHEN first_generation=1 THEN 'First Generation'
                ELSE 'Others'
            END category,

            COUNT(*) students

        FROM student_lifecycle

        {where_clause}

        GROUP BY category
    """).fetchdf()

    fig = px.bar(
        fg,
        x="category",
        y="students",
        color="students",
        title="First Generation Students"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ==========================================================
    # DATA PREVIEW
    # ==========================================================

    with st.expander("📄 View Admission Data"):

        df = conn.execute(f"""
            SELECT *

            FROM student_lifecycle

            {where_clause}

            ORDER BY branch, student_name
        """).fetchdf()

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    conn.close()