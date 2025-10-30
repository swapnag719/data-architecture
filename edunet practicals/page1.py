import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.title("student registration form")
st.text_input("enter student name")
st.text_input("enter student rollno")
st.text_input("enter student branch")
st.text_input("enter mobile number")
st.text_input("enter email id")
st.text_input("enter address")
st.text_input("enter city")
st.text_input("enter state")
st.text_input("enter date of birth")
st.multiselect("select hobbies", ["reading", "writing", "coding", "travelling"])
st.slider("year of study, 1 to 4", 1, 4)
if  st.button("submit"):
    st.text("form submitted successfully")
    st.text("thank you for registering")
    st.ballons()
    st.write("thank you for registering")