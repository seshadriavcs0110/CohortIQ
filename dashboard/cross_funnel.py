import streamlit as st
import plotly.express as px
import pandas as pd

from utils.query import run_query


def show():

    st.title("🔄 Cross-Funnel Analytics")

    # ============================================================
    # Load Student Lifecycle
    # ============================================================

    df = run_query("""
        SELECT *
        FROM student_lifecycle
    """)

    # ============================================================
    # Sidebar Filters
    # ============================================================

    st.sidebar.header("Filters")

    # Institution (Optional)

    if "institution" in df.columns:

        institution = st.sidebar.selectbox(
            "Institution",
            ["All"] + sorted(df["institution"].dropna().unique().tolist())
        )

        if institution != "All":
            df = df[df["institution"] == institution]

    # Branch

    branch = st.sidebar.selectbox(
        "Branch",
        ["All"] + sorted(df["branch"].dropna().unique().tolist())
    )

    if branch != "All":
        df = df[df["branch"] == branch]

    # Batch

    if "batch" in df.columns:

        batch = st.sidebar.selectbox(
            "Batch",
            ["All"] + sorted(df["batch"].dropna().unique().tolist())
        )

        if batch != "All":
            df = df[df["batch"] == batch]

    # Year

    if "year_of_study" in df.columns:

        year = st.sidebar.selectbox(
            "Year of Study",
            ["All"] + sorted(df["year_of_study"].dropna().unique().tolist())
        )

        if year != "All":
            df = df[df["year_of_study"] == year]

    # Student

    student = st.sidebar.selectbox(
        "Student",
        ["All"] + sorted(df["student_name"].dropna().unique().tolist())
    )

    student_df = None

    if student != "All":
        student_df = df[df["student_name"] == student]

    # ============================================================
    # Breadcrumb
    # ============================================================

    breadcrumb = "Institution"

    if branch != "All":
        breadcrumb += f" > {branch}"

    if "batch" in locals() and batch != "All":
        breadcrumb += f" > {batch}"

    if "year" in locals() and year != "All":
        breadcrumb += f" > {year}"

    if student != "All":
        breadcrumb += f" > {student}"

    st.caption(breadcrumb)

    # ============================================================
    # KPI Cards
    # ============================================================

    total_students = len(df)

    avg_cgpa = round(df["cgpa"].mean(), 2)

    avg_package = round(df["package_lpa"].mean(), 2)

    placement_percentage = round(
        (df["placement_status"] == "Placed").mean() * 100,
        2
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("👨‍🎓 Students", total_students)
    c2.metric("🎓 Avg CGPA", avg_cgpa)
    c3.metric("📈 Placement %", f"{placement_percentage}%")
    c4.metric("💰 Avg Package", f"{avg_package} LPA")

    st.divider()

    # ============================================================
    # Student Lifecycle Funnel
    # ============================================================

    st.subheader("🎯 Student Lifecycle Funnel")

    funnel = pd.DataFrame({

        "Stage": [

            "Admissions",

            "Academically Eligible",

            "Placement Eligible",

            "Placed"

        ],

        "Students": [

            len(df),

            len(df[df["cgpa"] >= 6]),

            len(df[
                (df["cgpa"] >= 6) &
                (df["backlogs"] <= 2)
            ]),

            len(df[df["placement_status"] == "Placed"])

        ]

    })

    fig = px.funnel(
        funnel,
        x="Students",
        y="Stage"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ============================================================
    # Branch Performance
    # ============================================================

    branch_df = (

        df

        .groupby("branch")

        .agg(

            avg_cgpa=("cgpa", "mean"),

            avg_attendance=("attendance", "mean"),

            avg_backlogs=("backlogs", "mean"),

            avg_package=("package_lpa", "mean"),

            placement_percentage=(

                "placement_status",

                lambda x: (x == "Placed").mean() * 100

            )

        )

        .reset_index()

    )

    left, right = st.columns(2)

    with left:

        fig = px.scatter(

            branch_df,

            x="avg_cgpa",

            y="placement_percentage",

            color="branch",

            size="avg_package",

            title="CGPA vs Placement"

        )

        st.plotly_chart(fig, use_container_width=True)

    with right:

        fig = px.scatter(

            branch_df,

            x="avg_attendance",

            y="placement_percentage",

            color="branch",

            size="avg_package",

            title="Attendance vs Placement"

        )

        st.plotly_chart(fig, use_container_width=True)

    fig = px.scatter(

        branch_df,

        x="avg_backlogs",

        y="placement_percentage",

        color="branch",

        size="avg_package",

        title="Backlogs vs Placement"

    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("📊 Branch Scorecard")

    st.dataframe(

        branch_df,

        use_container_width=True,

        hide_index=True

    )

    # ============================================================
    # Student Journey
    # ============================================================

    if student_df is not None:

        st.subheader("👨‍🎓 Student Journey")

        s = student_df.iloc[0]

        col1, col2 = st.columns(2)

        with col1:

            st.info(f"""
Admission

Branch : {s.branch}

Admission Type : {s.admission_type}

12th % : {s.twelfth_percentage}

Entrance Rank : {s.entrance_rank}
""")

            st.info(f"""
Academics

CGPA : {s.cgpa}

Attendance : {s.attendance}

Backlogs : {s.backlogs}
""")

        with col2:

            st.success(f"""
Placement

Status : {s.placement_status}

Company : {s.company_name}

Package : {s.package_lpa}
""")

    # ============================================================
    # Risk Students
    # ============================================================

    st.subheader("⚠ Students Requiring Intervention")

    risk = df[

        (df["cgpa"] < 6)

        |

        (df["attendance"] < 75)

        |

        (df["backlogs"] > 2)

    ]

    st.dataframe(

        risk,

        use_container_width=True,

        hide_index=True

    )

    # ============================================================
    # Executive Recommendation
    # ============================================================

    st.subheader("🧠 Executive Recommendation")

    if placement_percentage >= 90:

        st.success(
            "Excellent placement performance across the selected cohort."
        )

    elif placement_percentage >= 75:

        st.warning(
            "Placement performance is good. Additional interventions can further improve outcomes."
        )

    else:

        st.error(
            "Placement performance is below target. Immediate academic and placement interventions are recommended."
        )