import streamlit as st 

st.markdown("""
<style>
    .stButton > button{
        background-color:green;
        color:white;
        border-radius:50%; 
        }
        
    
</style>








""",unsafe_allow_html=True)
















st.title("welcom to basic streamlit app")
name = st.text_input("Enter your name")
DOB = st.date_input("Select your date of birth")
age =st.slider("Select your Age",1,100)
email = st.text_input("Enter your email") 
city =st.selectbox("Select your sity",["Delhi","Mumbai","NAshik","Pune"])
education = st.selectbox("Select education",["High school","B.E","Master's degree","PhD","Graduate"]) 


if st.button("show details"):
    st.write("Name",name)
    st.write("DOB",DOB)
    st.write("Age",age)
    st.write("Email",email)
    st.write("City",city)
    st.write("Education",education)
    