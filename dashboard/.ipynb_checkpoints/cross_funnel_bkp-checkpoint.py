import streamlit as st
import plotly.express as px

from utils.query import run_query


def show():

    st.title("🔄 Cross-Funnel Analytics")

    # ==========================================
    # KPI SECTION
    # ==========================================

    kpi = run_query("""

        SELECT

            COUNT(*) total_students,

            ROUND(AVG(cgpa),2) avg_cgpa,

            ROUND(AVG(package_lpa),2) avg_package,

            ROUND(
                100.0 *
                SUM(CASE WHEN placement_status='Placed' THEN 1 ELSE 0 END)
                / COUNT(*),2
            ) placement_percentage

        FROM student_lifecycle

    """)

    c1,c2,c3,c4 = st.columns(4)

    c1.metric("👨‍🎓 Students", int(kpi.total_students.iloc[0]))
    c2.metric("🎓 Avg CGPA", kpi.avg_cgpa.iloc[0])
    c3.metric("📈 Placement %", f"{kpi.placement_percentage.iloc[0]} %")
    c4.metric("💰 Avg Package", f"{kpi.avg_package.iloc[0]} LPA")

    st.divider()

    # ==========================================
    # Branch Performance
    # ==========================================

    branch = run_query("""

        SELECT *

        FROM vw_branch_performance

    """)

    left,right = st.columns(2)

    with left:

        fig = px.scatter(

            branch,

            x="avg_cgpa",

            y="placement_percentage",

            color="branch",

            size="avg_package",

            title="CGPA vs Placement %"

        )

        st.plotly_chart(fig,use_container_width=True)

    with right:

        fig = px.scatter(

            branch,

            x="avg_attendance",

            y="placement_percentage",

            color="branch",

            size="avg_package",

            title="Attendance vs Placement %"

        )

        st.plotly_chart(fig,use_container_width=True)

    # ==========================================
    # Backlogs
    # ==========================================

    fig = px.scatter(

        branch,

        x="avg_backlogs",

        y="placement_percentage",

        color="branch",

        size="avg_package",

        title="Backlogs vs Placement"

    )

    st.plotly_chart(fig,use_container_width=True)

    # ==========================================
    # Branch Scorecard
    # ==========================================

    st.subheader("📊 Branch Performance Scorecard")

    st.dataframe(

        branch,

        use_container_width=True,

        hide_index=True

    )

    # ==========================================
    # Cross Funnel
    # ==========================================

    st.subheader("🎯 Student Lifecycle Funnel")

    funnel = run_query("""

        SELECT *

        FROM vw_cross_funnel

    """)

    st.dataframe(

        funnel,

        use_container_width=True,

        hide_index=True

    )

    # ==========================================
    # Risk Students
    # ==========================================

    st.subheader("⚠ Students Requiring Intervention")

    risk = run_query("""

        SELECT *

        FROM vw_at_risk_students

        LIMIT 20

    """)

    st.dataframe(

        risk,

        use_container_width=True,

        hide_index=True

    )

    # ==========================================
    # Management Recommendations
    # ==========================================

    st.subheader("🧠 Executive Recommendations")

    rec = run_query("""

        SELECT *

        FROM vw_management_recommendations

    """)

    for _, row in rec.iterrows():

        if row["category"] == "Excellent":

            st.success(
                f"🟢 {row['branch']} : {row['recommendation']}"
            )

        elif row["category"] == "Needs Monitoring":

            st.warning(
                f"🟡 {row['branch']} : {row['recommendation']}"
            )

        else:

            st.error(
                f"🔴 {row['branch']} : {row['recommendation']}"
            )