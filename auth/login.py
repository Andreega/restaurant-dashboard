import streamlit as st

def login():

    st.title("🔐 Вхід у систему")

    username = st.text_input(
        "Логін"
    )

    password = st.text_input(
        "Пароль",
        type="password"
    )

    if st.button("Увійти"):

        if username == "admin" and password == "12345":

            st.session_state["logged"] = True
            st.success("Успішний вхід")

        else:

            st.error("Невірний логін або пароль")
