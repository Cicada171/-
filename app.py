import streamlit as st
import laba1, laba2, laba3, laba4, laba5, laba6

st.set_page_config(page_title="Crypto Dashboard", layout="centered", page_icon="🔑")

st.sidebar.title(" Лабораторные работы")
st.sidebar.markdown("---")
lab_choice = st.sidebar.radio("Выберите модуль:", [
    "Лаба 1: Шифр одноалфавитной замены", 
    "Лаба 2: Немецкий шифр", 
    "Лаба 3: Блочный RC5",
    "Лаба 4: Потоковый RC5",
    "Лаба 5: Эль-Гамаль (Асимметрия)",
    "Лаба 6: Хеширование RC5"
])

st.title(f" {lab_choice}")
st.markdown("---")

# Логика отображения интерфейсов
if "Лаба 1" in lab_choice:
    lang = st.selectbox("Язык:", ["ru", "en"])
    text = st.text_area("Введите текст:")
    key_str = st.text_input("Ключ (напр. a=o b=v):")
    action = st.radio("Действие:", ["1 - Шифровать текст", "2 - Дешифровать текст", "3 - Взломать"])
    if st.button("ВЫПОЛНИТЬ"):
        st.success(laba1.run_lab1(lang, text, key_str, action))

elif "Лаба 2" in lab_choice:
    text = st.text_area("Текст:")
    key = st.text_input("Ключевое слово:")
    action = st.radio("Действие:", ["1 — Зашифровать", "2 — Расшифровать"])
    if st.button("ВЫПОЛНИТЬ"):
        st.success(laba2.run_lab2(text, key, action))

elif "Лаба 3" in lab_choice:
    text = st.text_area("Текст:")
    key = st.text_input("Ключ:")
    action = st.radio("Действие:", ["1 — Зашифровать", "2 — Расшифровать"])
    if st.button("ВЫПОЛНИТЬ"):
        st.success(laba3.run_lab3(text, key, action))

elif "Лаба 4" in lab_choice:
    text = st.text_area("Текст:")
    key = st.text_input("Ключ (16 символов):", max_chars=16)
    action = st.radio("Действие:", ["1 — Зашифровать", "2 — Расшифровать"])
    if st.button("ВЫПОЛНИТЬ"):
        st.success(laba4.run_lab4(text, key, action))

elif "Лаба 5" in lab_choice:
    text = st.text_area("Текст:")
    action = st.radio("Действие:", ["1 — Зашифровать", "2 — Расшифровать"])
    if st.button("ВЫПОЛНИТЬ"):
        st.success(laba5.run_lab5(text, action))

elif "Лаба 6" in lab_choice:
    st.info("Генерация 64-битного хэша на основе алгоритма RC5")
    text = st.text_area("Введите исходный текст:")
    if st.button("СГЕНЕРИРОВАТЬ ХЭШ"):
        st.code(laba6.run_lab6(text))

