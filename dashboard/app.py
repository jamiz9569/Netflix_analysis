try:
    import streamlit as st
except ImportError:
    class _StreamlitStub:
        def title(self, text):
            print(text)
        def subheader(self, text):
            print(text)
        def write(self, *args, **kwargs):
            print(*args, **kwargs)
        def bar_chart(self, data):
            print(data)
    st = _StreamlitStub()
    print("streamlit is not installed. Install it with `pip install streamlit` to view the dashboard in a browser.")

import pandas as pd

df = pd.read_csv("../data/Netflix_data.csv" , sep="\t")

st.title("Netflix Content Analysis Dashboard")

st.subheader("Dataset Overview")
st.write(df.head())

st.subheader("Movies vs TV Shows")
st.bar_chart(df["type"].value_counts())