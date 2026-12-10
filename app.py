import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="India Job Market Dashboard", layout="wide")
st.title("India Job Market Dashboard")
st.caption("Data: Adzuna API (sample of 450 postings, Dec 2026). "
           "Skill counts are estimates from shortened descriptions.")

df = pd.read_csv("jobs_public.csv")
df = df[df["city"] != "India"]

role = st.sidebar.multiselect("Role searched", df["search_role"].unique(),
                              default=list(df["search_role"].unique()))
df = df[df["search_role"].isin(role)]

c1, c2 = st.columns(2)
cities = df["city"].value_counts().head(10).reset_index()
cities.columns = ["city", "jobs"]
c1.plotly_chart(px.bar(cities, x="city", y="jobs", title="Top cities"),
                use_container_width=True)

skill_cols = [c for c in df.columns if c.startswith("skill_")]
skills = df[skill_cols].sum().reset_index()
skills.columns = ["skill", "jobs"]
skills["skill"] = skills["skill"].str.replace("skill_", "")
fig = px.bar(skills, x="jobs", y="skill", orientation="h", title="Top skills")
fig.update_layout(yaxis={"categoryorder": "total ascending"})
c2.plotly_chart(fig, use_container_width=True)

st.subheader("Jobs")
table = df[["title", "company", "city", "search_role"]].fillna("Not listed")
st.dataframe(table, hide_index=True)
