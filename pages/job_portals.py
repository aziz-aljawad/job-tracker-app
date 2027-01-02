import streamlit as st
import pandas as pd
import job_helpers as jh
import ui_helpers as uh
st.title('Job Applications Tracker')
st.subheader("Job Portals", divider=True,icon="🔎")



with st.form(key="search_form"):
    col1, col2,col3 = st.columns([2,2, 1])
    with col1:
        query = st.text_input(
            label="Search",
            placeholder="Search by keyword...",
            label_visibility="collapsed",
            required=True
        )
    with col2:
        location = st.text_input(
            label="Location",
            placeholder="Search by location...",
            label_visibility="collapsed",
            required=True
        )
    with col3:
        submitted = st.form_submit_button("Search", use_container_width=True)
if submitted:
    st.write(f"Showing results for: **{query}** at **{location}**")
    try:
        # Live API call to fetch data from Naukri Gulf portal based on user input
        # raw_df = jh.get_Naukrigulf_portal_raw_df(query=query, location=location)
        # For demonstration purposes, we will use a static CSV file instead 
        # of making an actual API call , to save usage of the API.
        raw_df = pd.read_csv("job_portals_data/naukri_gulf_data.csv")
        cleaned_df = jh.get_clean_naukrigulf_df(raw_df)
        # 1. Enable single-row selection on the dataframe
        uh.selectable_table(cleaned_df)
    except ValueError as e:
        st.error(str(e))
