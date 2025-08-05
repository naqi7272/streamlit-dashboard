import streamlit as st
import pandas as pd

data = pd.DataFrame({
    "Product": ["A", "B", "C"],
    "Sales": [120, 230, 340]
})

st.title("Simple Sales Dashboard")
st.write("This is an interactive dashboard for beginners!")
st.dataframe(data)
st.bar_chart(data.set_index("Product"))
product = st.selectbox("Select Product", data["Product"])
filtered = data[data["Product"] == product]
st.write(f"Sales for {product}: {filtered['Sales'].values[0]}")
