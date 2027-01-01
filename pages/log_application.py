import streamlit as st
import pandas as pd
import job_helpers as jh
import ui_helpers as uh
import uuid

#Title and Subheader
uh.show_page_head(title="Log Application",icon="📝")

st.write("In here you log a new job application")
with st.form("my_form",clear_on_submit=True):
    company_name = st.text_input("Company Name",required=True)
    job_title = st.text_input("Job title",required=True)
    applied_date = st.date_input("Applied Date",required=True)
    job_url =st.text_input("Job Url",required=True,type="url")
    application_status = st.radio(
    "What's the status of this job application?",
    jh.job_statuses,
    captions=[
        "you are on the first step of success.",
        "Good luck with the interview",
        "Better luck, Next Time",
        "Congrats"
    ],
)
    submitted = st.form_submit_button("Submit")
    if submitted:
        new_id = str(uuid.uuid4())
        new_job=jh.create_new_job_application_dict(new_id,company_name,job_title,applied_date,application_status,job_url)
        if 'df' not in st.session_state:
            new_df = jh.create_new_job_tracker_df_with_application(new_job)
            st.session_state['df'] = new_df
            uh.show_succes_message('A New Job Application has been registred succesfully',3)
        else:
            st.session_state.df = jh.add_new_job_application(st.session_state.df,new_job)
            uh.show_succes_message('A New Job Application has been registred succesfully',3)
# Upload File Section
uploaded_file = st.file_uploader("Or Import a Job Tracker List csv File:",type="csv")
if uploaded_file is not None:
    uploaded_jobs_df = pd.read_csv(uploaded_file)
    if 'df' not in st.session_state:
        st.session_state['df'] = uploaded_jobs_df
        st.dataframe(st.session_state['df'],column_config=uh.job_tracker_column_configs,hide_index=True)
    else:   
        st.session_state.df = jh.combine_2_job_trackers(uploaded_jobs_df,st.session_state.df)
        st.dataframe(st.session_state.df,column_config=uh.job_tracker_column_configs,hide_index=True)