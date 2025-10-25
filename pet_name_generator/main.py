import langchain_helper as lch
import streamlit as st

st.title("Pet Name Generator")

animal_type=st.sidebar.selectbox("What is your pet?",["dog","cat","lion","cheetah","tiger","elephant"])
pet_color=st.sidebar.text_area(f"What color is your {animal_type}?",max_chars=15)

if st.button("Generate Names"):
    with st.spinner("Generating names..."):
        response=lch.generate_pet_name(animal_type,pet_color)
        st.success("Names Generated!")
        st.write(response["pet_names"])