import streamlit as st
import plotly.express as px

from utils.query import run_query


def show():

    st.title("📚 Academics Dashboard")

    # ======================================================
    # KPI SECTION
    # ======================================================

    kpi = run_query("""

        SELECT
            ROUND(AVG(cgpa),2) avg_cgpa,
            ROUND(AVG(attendance),2) avg_attendance,
            ROUND(AVG(backlogs),2) avg_backlogs,
            COUNT(*) total_students
        FROM student_lifecycle

    """)

    risk = run_query("""

        SELECT COUNT(*) at_risk
        FROM vw_at_risk_students

    """)

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "👨‍🎓 Students",
        f"{int(kpi.total_students.iloc[0]):,}"
    )

    c2.metric(
        "🎓 Average CGPA",
        kpi.avg_cgpa.iloc[0]
    )

    c3.metric(
        "📅 Attendance",
        f"{kpi.avg_attendance.iloc[0]} %"
    )

    c4.metric(
        "⚠ At Risk",
        int(risk.at_risk.iloc[0])
    )

    st.divider()

    # ======================================================
    # BRANCH PERFORMANCE
    # ======================================================

    branch = run_query("""

        SELECT
            branch,
            avg_cgpa,
            avg_attendance,
            avg_backlogs
        FROM vw_branch_performance
        ORDER BY avg_cgpa DESC

    """)

    col1, col2 = st.columns(2)

    with col1:

        fig = px.bar(
            branch,
            x="branch",
            y="avg_cgpa",
            color="avg_cgpa",
            title="Average CGPA by Branch",
            text_auto=".2f"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        fig = px.bar(
            branch,
            x="branch",
            y="avg_attendance",
            color="avg_attendance",
            title="Average Attendance by Branch",
            text_auto=".1f"
        )

        st.plotly_chart(fig, use_container_width=True)

    # ======================================================
    # BACKLOG ANALYSIS
    # ======================================================

    fig = px.bar(
        branch,
        x="branch",
        y="avg_backlogs",
        color="avg_backlogs",
        title="Average Backlogs by Branch",
        text_auto=".2f"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ======================================================
    # CGPA DISTRIBUTION
    # ======================================================

    cgpa = run_query("""

        SELECT cgpa
        FROM student_lifecycle
        WHERE cgpa IS NOT NULL

    """)

    fig = px.histogram(
        cgpa,
        x="cgpa",
        nbins=15,
        title="CGPA Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ======================================================
    # TOP PERFORMERS
    # ======================================================

    st.subheader("🏆 Top Academic Performers")

    toppers = run_query("""

        SELECT
            student_id,
            student_name,
            branch,
            cgpa,
            attendance,
            backlogs
        FROM student_lifecycle
        ORDER BY cgpa DESC,
                 attendance DESC
        LIMIT 20

    """)

    st.dataframe(
        toppers,
        use_container_width=True,
        hide_index=True
    )

    # ======================================================
    # AT-RISK STUDENTS
    # ======================================================

    st.subheader("⚠ Students Requiring Academic Attention")

    risk_students = run_query("""

        SELECT *
        FROM vw_at_risk_students

    """)

    st.dataframe(
        risk_students,
        use_container_width=True,
        hide_index=True
    )

    # ======================================================
    # ACADEMIC INSIGHTS
    # ======================================================

    st.subheader("🎯 Academic Insights")

    insights = False

    for _, row in branch.iterrows():

        # CGPA
    
        if row.avg_cgpa >= 8.0:
    
            insights = True
    
            st.success(
                f"✅ {row.branch}: Excellent academic performance "
                f"(Average CGPA: {row.avg_cgpa:.2f})"
            )
    
        elif row.avg_cgpa >= 7.0:
    
            insights = True
    
            st.info(
                f"📘 {row.branch}: Good academic performance "
                f"(Average CGPA: {row.avg_cgpa:.2f})"
            )
    
        else:
    
            insights = True
    
            st.error(
                f"🔴 {row.branch}: Academic intervention recommended "
                f"(Average CGPA: {row.avg_cgpa:.2f})"
            )
    
        # Attendance
    
        if row.avg_attendance < 80:
    
            insights = True
    
            st.warning(
                f"⚠ {row.branch}: Attendance below expected level "
                f"({row.avg_attendance:.1f}%)"
            )

    #