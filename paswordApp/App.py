import streamlit as st
st.title ("password Analyser")
password=st.text_input("Enter the password ", type="password")
#st.button("validate"):

if st.button("validate"):
    upper=lower=digit=special=False
    for ch in password:
        if ch.isupper():
            upper=True
        elif ch.islower():
            lower=True    
        elif ch.isdigit():
            digit=True
        else:
            special=True

    if len(password)>=8 and upper and lower and digit and special:
         st.success("Strong password . THANK YOU ")       
    else:
         st.error("Invalied password ")         

         if len(password)<8:
             st.write("password must contain at least 8 chars")
         if not upper:
              st.write("must contain uppercase")
         if not lower:
              st.write("must contain lowercase")     
         if not digit:
              st.write("must contain digit")
         if not special:
              st.write("must contain special")       
             



