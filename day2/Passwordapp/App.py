import streamlit as st
st.title("password analyser")
password=st.text_input("enter the password",type="password")
#st.button("validate")
if st.button("validation"):
    upper=lower=digit=special=False
    for ch in password:
        if ch.isupper():
            upper=True
        if ch.islower():
            lower=True
        if ch.isdigit():
            digit=True
        else:
            special=True
    if len(password)>=8 and upper and lower and special:
        st.success("strong password..Thank you")
    
    else:
        st.error("invalid password")
    if len(password)<8:
        st.write("password must contain at least 8 chrecters")
    if not upper:
        st.write("password must contain at least upper charecter")
    if not lower:
        st.write("password must contain at least lower charecter")
    if not digit:
        st.write("password must contain at least digit charecter")
    if not special:
        st.write("password must contain at least special charecter")
