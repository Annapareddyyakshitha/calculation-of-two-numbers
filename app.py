from helpers import *
import streamlit as st

st.title("Basic Calculator")

n1 = st.number_input("Enter the 1st number:")
n2 = st.number_input("Enter the 2nd number:")

#st.write("Select the option from below")
#st.write("Type 1 -- Addition")
#st.write("Type 2 -- Multiply") 
#st.write("Type 3 -- Divide")
#st.write("Type 4 -- Subtract")

#operator = int(st.number_input("Enter the option between 1-4 based on required operation"))
operator = st.selectbox("Select the option",['Addition','Multiply','Divide','Subtract'])

#a = st.button("show result")
# st.write(a)

if st.button("Show Result"):
    if operator == "Addition":
        st.write(add(n1,n2))
    elif operator == "Multiply":
        st.write(multiply(n1,n2))
    elif operator == "Divide":
        st.write(divide(n1,n2))
    elif operator == "Subtract":
        st.write(subtract(n1,n2))
    else:
        st.write("You have entered wrong option.")