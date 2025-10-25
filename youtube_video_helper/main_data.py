import streamlit as st
import langchain_with_data as lwd
import textwrap

st.title("Youtube Assistant")

with st.sidebar:
    with st.form(key="my_form"):
        youtube_url=st.sidebar.text_area(
            label="What is the youtube url?",
            max_chars=100
        )
        query=st.sidebar.text_area(
            label="what is the query?",
            key="query",
        )
        submit_button=st.form_submit_button(label="submit")

if query and youtube_url:
    db=lwd.create_vector_db_from_youtube(youtube_url)
    response,docs =lwd.get_response_from_query(db,query)
    st.subheader("Answer")
    st.text(textwrap.fill(response,width=80))