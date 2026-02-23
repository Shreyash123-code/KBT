import streamlit as st 

st.title("welcom to basic streamlit app")
#name = st.text_input("Enter your name")
age =st.slider("Select your Age",1,100) 
city =st.selectbox("Select your sity",["Delhi","Mumbai","NAshik","Pune"]) 
if st.button("show details"):
    #st.write("Name",name)
    st.write("Age",age)
    st.write("City",city)
    
    
