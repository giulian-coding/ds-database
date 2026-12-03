import streamlit as st
import pandas as pd
import numpy as np

df = pd.DataFrame({
  'first column': [1, 2, 3, 4],
  'second column': [10, 20, 30, 40]
})

print(df)

st.write("Test")
st.write(df)


dataframe = np.random.randn(10, 20)
st.dataframe(dataframe)