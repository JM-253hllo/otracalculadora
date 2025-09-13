import streamlit as st
st.title("ingresa tus numeros :P")
num1 = st.number_input("primer numero aca :P")
num2 = st.number_input("y aca el segundo :P")
try:
    if st.button("SUMAR"):
        res = num1 + num2
        st.text(f"{num1} + {num2} = {res}")
    if st.button("RESTAR"):
        res = num1 - num2
        st.text(f"{num1} - {num2} = {res}")
    if st.button("DIVIDIR"):
        if num2 != 0:
            res = num1 / num2
            st.text(f"{num1} / {num2} = {res}")
        else:
            st.text("no c puede dividir por 0")
    if st.button("MULTIPLICAR"):
        res = num1 * num2
        st.text(f"{num1} x {num2} = {res}")
    st.image("https://i.pinimg.com/736x/b3/f0/84/b3f0848955a8bc6cc5c5cde06cc62b5c.jpg", caption="q vago q sos, igual gracias por usar la calculadora :)")
except:
    st.text("parece que algo fue mal :(")