import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


# Page Configuration
st.set_page_config(
    page_title="Rashi's Retail Analytics",
    page_icon="📊",
    layout="wide"
)


# Dark Theme CSS
st.markdown("""
<style>

.stApp {
    background-color:#0b0f14;
    color:white;
}

h1 {
    text-align:center;
    color:#4da6ff;
    font-size:45px;
}

h2,h3 {
    color:white;
}

.card {
    background:linear-gradient(135deg,#161b22,#21262d);
    padding:25px;
    border-radius:20px;
    text-align:center;
    border:1px solid #30363d;
    box-shadow:0px 0px 15px #000000;
}

.card h2 {
    color:#4da6ff;
}

.stButton button {
    background:#4da6ff;
    color:white;
}

.footer {
    text-align:center;
    color:gray;
    margin-top:40px;
}

</style>

""", unsafe_allow_html=True)



# Load Data

df = pd.read_csv("data/sales.csv")


# Revenue Column

df["Revenue"] = df["Quantity"] * df["Price"]



# Header

st.markdown(
"""
<h1>📊 Rashi's Retail Analytics</h1>

<h3 style="text-align:center;">
Retail Sales Intelligence & Business Insights Dashboard
</h3>

""",
unsafe_allow_html=True
)


st.divider()



# Sidebar

st.sidebar.title("⚙️ Dashboard Control")


category = st.sidebar.multiselect(
    "Select Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)



filtered = df[df["Category"].isin(category)]



# KPI

total_revenue = filtered["Revenue"].sum()

total_units = filtered["Quantity"].sum()


top_product = (
    filtered.groupby("Product")["Revenue"]
    .sum()
    .idxmax()
)



# KPI Cards

col1,col2,col3 = st.columns(3)


with col1:
    st.markdown(
    f"""
    <div class="card">
    <h3>💰 Total Revenue</h3>
    <h2>₹ {total_revenue:,}</h2>
    </div>
    """,
    unsafe_allow_html=True
    )


with col2:
    st.markdown(
    f"""
    <div class="card">
    <h3>📦 Units Sold</h3>
    <h2>{total_units}</h2>
    </div>
    """,
    unsafe_allow_html=True
    )


with col3:
    st.markdown(
    f"""
    <div class="card">
    <h3>🏆 Best Product</h3>
    <h2>{top_product}</h2>
    </div>
    """,
    unsafe_allow_html=True
    )



st.divider()



# Pie Chart

st.subheader("📌 Category Revenue Distribution")


category_sales = (
    filtered.groupby("Category")["Revenue"]
    .sum()
)



fig,ax = plt.subplots()


fig.patch.set_facecolor("#0b0f14")

ax.set_facecolor("#0b0f14")


ax.pie(
    category_sales,
    labels=category_sales.index,
    autopct="%1.1f%%",
    textprops={"color":"white"},
    startangle=90
)


st.pyplot(fig)




# Product Revenue Chart

st.subheader("📈 Product Revenue Performance")


product_sales = (
    filtered.groupby("Product")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)



fig,ax = plt.subplots(figsize=(10,4))


fig.patch.set_facecolor("#0b0f14")

ax.set_facecolor("#0b0f14")


product_sales.plot(
    kind="bar",
    ax=ax
)



ax.tick_params(colors="white")


ax.set_xlabel(
    "Products",
    color="white"
)

ax.set_ylabel(
    "Revenue",
    color="white"
)



plt.xticks(
    rotation=45,
    color="white"
)


st.pyplot(fig)




# Category Quantity Chart


st.subheader("📦 Category Wise Units Sold")



category_quantity = (
    filtered.groupby("Category")["Quantity"]
    .sum()
)



fig,ax = plt.subplots(figsize=(9,4))


fig.patch.set_facecolor("#0b0f14")

ax.set_facecolor("#0b0f14")


category_quantity.plot(
    kind="bar",
    ax=ax
)



ax.tick_params(colors="white")


plt.xticks(
    rotation=45,
    color="white"
)


st.pyplot(fig)




# Top Products Table


st.subheader("🏅 Top 5 Selling Products")


top_products = (
    filtered.groupby("Product")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)


st.table(top_products)



# Data View


st.subheader("📋 Sales Records")


st.dataframe(
    filtered,
    use_container_width=True
)



# Download


csv = filtered.to_csv(index=False)


st.download_button(
    label="⬇️ Download Sales Report",
    data=csv,
    file_name="Rashi_Retail_Report.csv",
    mime="text/csv"
)



# Footer

st.markdown(
"""
<div class="footer">

✨ Rashi's Retail Analytics  
Built with Python | Pandas | Matplotlib | Streamlit

</div>

""",
unsafe_allow_html=True
)