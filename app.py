import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 🎨 Page setup
st.set_page_config(page_title="Amazon Best Sellers Dashboard", page_icon="📚", layout="wide")

st.title("📚 Amazon Best Sellers Dashboard (2009–2019)")
st.markdown("### Explore trends, genres, and ratings of top-selling books on Amazon! ✨")

# 🧠 Load dataset
@st.cache_data
def load_data():
    return pd.read_csv("bestsellers.csv")

df = load_data()
st.success("✅ Data loaded successfully!")

# 🧭 Sidebar filters
st.sidebar.header("🔍 Filter Options")
genre = st.sidebar.selectbox("Select Genre", ["All"] + list(df["Genre"].unique()))
year = st.sidebar.slider("Select Year", int(df["Year"].min()), int(df["Year"].max()), (int(df["Year"].min()), int(df["Year"].max())))

# 🎯 Apply filters
filtered_df = df.copy()
if genre != "All":
    filtered_df = filtered_df[filtered_df["Genre"] == genre]
filtered_df = filtered_df[(filtered_df["Year"] >= year[0]) & (filtered_df["Year"] <= year[1])]

# 📊 Display filtered data
st.subheader(f"📈 Showing {len(filtered_df)} books")
st.dataframe(filtered_df)

# 🌟 Average rating by genre
st.markdown("### ⭐ Average Rating by Genre")
avg_rating = filtered_df.groupby("Genre")["User Rating"].mean()
st.bar_chart(avg_rating)

# 💰 Price distribution
st.markdown("### 💰 Price Distribution")
fig, ax = plt.subplots()
ax.hist(filtered_df["Price"], bins=20, color="#FFB703", edgecolor="black")
ax.set_xlabel("Price ($)")
ax.set_ylabel("Number of Books")
st.pyplot(fig)

# 🏆 Top 5 authors
st.markdown("### 🏆 Top 5 Most Frequent Authors")
top_authors = filtered_df["Author"].value_counts().head(5)
st.bar_chart(top_authors)
