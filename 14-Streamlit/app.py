import streamlit as st
import pandas as pd
import numpy as np

# Title and description
st.title("Hello Streamlit")

# Display a simple text
st.write("Mera pehla Streamlit app")

# Create a simple DataFrame
data = {
    'A': [1, 2, 3, 4, 5],
    'B': [11, 12, 13, 14, 15]
}

# Display the DataFrame
st.write("Here is a simple DataFrame:")
df = pd.DataFrame(data)
st.write(df)

# Create a simple line chart
st.write("Here is a simple line chart:")
chart_data = pd.DataFrame(
    np.random.randn(20, 3), 
    columns=['a', 'b', 'c']
)
st.line_chart(chart_data)


