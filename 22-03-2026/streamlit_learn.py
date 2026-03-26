# 22-03-2026/streamlit_learn.py
import streamlit as st
st.set_page_config(
    page_title="streamlit demo app",
    page_icon="🚀",
    layout="wide",

)

#<h1>
st.title("Ultimate Data Science")
#subheader #<h3>
st.subheader("Topic 1")
# <p>
st.write("this is batch number 2 of ultimate data science bootcamp")
#tabs
tab1,tab2,tab3=st.tabs(['Home',"Dashboard","Settings"])
with tab1:
    #print("Welcome to home tab")
    st.write(("Welcome to home tab!"))

    cal1,cal2,cal3=st.columns(3)

    with cal1:
        st.write("Left section (home)")
        st.button("Click left side buton",type="primary")

    with cal2:
        st.write("Right section (home)")
        st.button("Click Right side buton",type="secondary")

    with cal3:
        st.write("Right section (home)")
        st.button("Click Right side buton",type="tertiary")

with tab2:
      st.write(("Welcome to dashboard tab!"))

with tab3:
  st.write(("Welcome to settings tab!"))

st.divider()

st.subheader("level 2")
#container
with st.container(height=200,border=True):
    for i in range(100):
         st.write(f"Hello{i}")

st.divider()

#input widgets
if st.button("Say Hello"):
    st.write("Hello there")

name=st.text_input("Enter name")
print(name)
st.write(f'Hello {name}')

count=0
if st.button("click here add 1 to the count"):
    count+=1
    st.write(f'Hello there, the current count is {count}')

u_name=st.text_input("User name")
p_u_name=st.text_input("password",type="password")
bio=st.text_area("tell about yourself", height=100)

st.subheader("Level 4-widgets")

import datetime
date=datetime.date.today()
picked_date=st.date_input("pick a date" ,date)
st.write(picked_date)

st.divider()
uploaded_file=st.file_uploader("upload csv",type=["csv","txt"])
from io import StringIO
if uploaded_file is not None:
    StringIO(uploaded_file.getvalue().decode("utf-8"))
    string_data=StringIO.read()
    st.code(string_data,language="text")
    st.write("file uploaded")
    st.success('file uploaded')
st.warning("File loading warning")
st.error("error")

st.divider
if "count" not in st.session_state:
    st.session_state.count=0
if st.button("increament"):
    st.session_state.count+=1

st.write(st.session_state.count)

st.divider()
import pandas as pd
import numpy as np
df=pd.DataFrame(np.random.randn(8,2),columns=["A","B"])
st.dataframe(df)
st.bar_chart(df)

st.image(r"/Users/iamsid/Downloads/HINDCOPPER_2026-01-16_12-03-06.png", caption="my image", width=30)
st.divider()

import time
bar=st.progress(0)
for percent in range(100):
    time.sleep(0.1)
    bar.progress(percent +1)

st.divider()

text_to_save='1,2,3,4,5'
st.download_button(
    label="dowload text file",
    data= text_to_save,
    file_name="dummy_csv.text",
    mime="text/plain"

)

