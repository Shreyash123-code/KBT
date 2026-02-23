import streamlit as st 
st.title("Simple chatbot") 
Question=st.text_input("Ask me anything")

if st.button("Get answer"):
    st.write("you asked:",Question)
    st.write("Chat bot is on the progress, I will answer you soon")