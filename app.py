import streamlit as st
from textblob import TextBlob

st.set_page_config(
    page_title="Spelling Checker",
    page_icon="✍️",
    layout="centered"
)

st.title("✍️ Spelling Checker")

st.write("Check and correct your spelling mistakes easily!")

st.markdown("---")

text = st.text_area(
    "Enter your text here:",
    placeholder="Type your sentence here..."
)

if st.button("Check Spelling"):

    if text.strip():

        corrected = str(TextBlob(text).correct())

        st.success("Spelling check completed!")

        st.subheader("Corrected Text")

        st.write(corrected)

    else:
        st.warning("Please enter some text.")
