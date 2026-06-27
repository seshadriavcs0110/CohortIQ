import streamlit as st
import plotly.express as px

from utils.query import run_query


def show():

    st.title("💼 Placements Dashboard")

    # ==========================================
    # KPI SECTION
    # ==========================================

    kpi = run_query("""

        SELECT
            COUNT(*) total_students,
            SUM(CASE WHEN placement_status='Placed' THEN 1 ELSE 0 END) placed_students,
            ROUND(
                100.0 *
                SUM(CASE WHEN placement_status='Placed' THEN 1 ELSE 0 END)
                / COUNT(*),2
            ) placement_percentage,
            ROUND(AVG(package_lpa),2) average_package
        FROM student_lifecycle

    """)

    c1,c2,c3,c4 = st.columns(4)

    c1.metric("👨‍🎓 Students", int(kpi.total_students.iloc[0]))
    c2.metric("✅ Placed", int(kpi.placed_students.iloc[0]))
    c3.metric("📈 Placement %", f"{kpi.placement_percentage.iloc[0]} %")
    c4.metric("💰 Avg Package", f"{kpi.average_package.iloc[0]} LPA")

    st.divider()

    # ==========================================
    # Branch Placement
    # ==========================================

    branch = run_query("""

        SELECT
            branch,
            placement_percentage,
            avg_package
        FROM vw_branch_performance
        ORDER BY placement_percentage DESC

    """)

    left,right = st.columns(2)

    with left:

        fig = px.bar(
            branch,
            x="branch",
            y="placement_percentage",
            color="placement_percentage",
            text_auto=".1f",
            title="Placement % by Branch"
        )

        st.plotly_chart(fig,use_container_width=True)

    with right:

        fig = px.bar(
            branch,
            x="branch",
            y="avg_package",
            color="avg_package",
            text_auto=".2f",
            title="Average Package by Branch"
        )

        st.plotly_chart(fig,use_container_width=True)

    # ==========================================
    # Company Hiring
    # ==========================================

    companies = run_query("""

        SELECT
            company_name,
            COUNT(*) hires
        FROM student_lifecycle
        WHERE placement_status='Placed'
        GROUP BY company_name
        ORDER BY hires DESC
        LIMIT 10

    """)

    fig = px.pie(
        companies,
        names="company_name",
        values="hires",
        title="Top Recruiters"
    )

    st.plotly_chart(fig,use_container_width=True)

    # ==========================================
    # Package Distribution
    # ==========================================

    packages = run_query("""

        SELECT package_lpa
        FROM student_lifecycle
        WHERE package_lpa IS NOT NULL

    """)

    fig = px.histogram(
        packages,
        x="package_lpa",
        nbins=12,
        title="Package Distribution"
    )

    st.plotly_chart(fig,use_container_width=True)

    # ==========================================
    # Highest Offers
    # ==========================================

    st.subheader("🏆 Highest Offers")

    top = run_query("""

        SELECT
            student_name,
            branch,
            company_name,
            package_lpa
        FROM student_lifecycle
        WHERE placement_status='Placed'
        ORDER BY package_lpa DESC
        LIMIT 20

    """)

    st.dataframe(top,use_container_width=True,hide_index=True)

    # ==========================================
    # Awaiting Placement
    # ==========================================

    st.subheader("📋 Students Awaiting Placement")

    pending = run_query("""

        SELECT
            student_id,
            student_name,
            branch,
            cgpa,
            attendance,
            backlogs
        FROM student_lifecycle
        WHERE placement_status<>'Placed'
        ORDER BY cgpa DESC

    """)

    st.dataframe(pending,use_container_width=True,hide_index=True)

    # ==========================================
    # Placement Insights
    # ==========================================

    st.subheader("🎯 Placement Insights")

    for _,row in branch.iterrows():

        if row.placement_percentage >= 80:

            st.success(
                f"✅ {row.branch} has an excellent placement rate ({row.placement_percentage:.1f}%)."
            )

        elif row.placement_percentage < 50:

            st.error(
                f"🔴 {row.branch} requires focused placement interventions ({row.placement_percentage:.1f}%)."
            )

        if row.avg_package >= 8:

            st.success(
                f"💰 {row.branch} has a strong average package of {row.avg_package:.2f} LPA."
            )

        elif row.avg_package < 4:

            st.warning(
                f"⚠ {row.branch} average package is below expectations ({row.avg_package:.2f} LPA)."
            )