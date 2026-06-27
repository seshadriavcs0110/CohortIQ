import streamlit as st


def render_recommendation_cards(df):

    if df.empty:
        st.warning("No management recommendations available.")
        return

    cols = st.columns(2)

    for i, (_, row) in enumerate(df.iterrows()):

        with cols[i % 2]:

            with st.container(border=True):

                # ---------- Status ----------
                category = row["category"]

                if "Strong" in category:
                    st.success(f"🟢 {row['branch']}")

                elif "Monitoring" in category:
                    st.warning(f"🟠 {row['branch']}")

                else:
                    st.error(f"🔴 {row['branch']}")

                st.write(f"**Category:** {category}")

                c1, c2 = st.columns(2)

                with c1:
                    st.metric(
                        "CGPA",
                        row["avg_cgpa"]
                    )

                    st.metric(
                        "Placement %",
                        f"{row['placement_percentage']}%"
                    )

                with c2:
                    st.metric(
                        "Attendance",
                        f"{row['avg_attendance']}%"
                    )

                    package = row["avg_package"]

                    if package is None:
                        package = 0

                    st.metric(
                        "Avg Package",
                        f"{package} LPA"
                    )

                st.metric(
                    "Average Backlogs",
                    row["avg_backlogs"]
                )

                st.info(row["recommendation"])