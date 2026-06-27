import streamlit as st


def render_recommendation_cards(df):

    if df.empty:
        st.warning("No recommendations available.")
        return

    cols = st.columns(2)

    for index, row in df.iterrows():

        with cols[index % 2]:

            status = "🟢"

            recommendation = str(row.get("recommendation", "")).lower()

            if "weak" in recommendation or "risk" in recommendation:
                status = "🔴"

            elif "improve" in recommendation:
                status = "🟠"

            st.markdown(
                f"""
<div style="background:#f8f9fa;
padding:18px;
border-radius:12px;
border-left:6px solid #1f77b4;
margin-bottom:18px;
box-shadow:0px 2px 8px rgba(0,0,0,0.08);">

<h4>{status} {row['branch']}</h4>

<b>Placement %</b><br>
{row['placement_percentage']}%

<br><br>

<b>Average CGPA</b><br>
{row['avg_cgpa']}

<br><br>

<b>Average Package</b><br>
{row['avg_package']} LPA

<hr>

<b>Recommendation</b>

<p>{row['recommendation']}</p>

</div>
                """,
                unsafe_allow_html=True,
            )