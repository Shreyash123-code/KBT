import streamlit as st 
st.title("Basic Calculator")

num1 =st.number_input("Enter your first number",format="%f")
num2 =st.number_input("Enter your second number",format="%f") 
Operation =st.selectbox("Choose operation",["add","Subtract","mul","div"]) 
if st.button("Calculate"):
    if Operation =="add":
        st.write(num1+num2)
        
    elif Operation =="Subtract":
        st.write(num1-num2)
        
    elif Operation =="mul":
        st.write(num1*num2)
        
    elif Operation =="div":
        if num2 !=0:
            st.write(num1/num2)
            
        else:
            st.write("Cannot divide by zero")