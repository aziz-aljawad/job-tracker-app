import streamlit as st
import job_helpers as jh
import time
@st.fragment
def show_succes_message(message:str,duration:int):
    message_area = st.empty()
    message_area.success(message)
    time.sleep(duration)
    message_area.empty()
def default_if_no_data_available():
    if 'df' not in st.session_state:
        st.session_state['df']= jh.init_df()
    st.dataframe(st.session_state['df'],column_config=job_tracker_column_configs)
    st.text("Nothing Here yet,Click on below button to add new Job:")
    if st.button("New Job"):
        st.switch_page("pages/log_application.py")
@st.fragment
def show_job_applications(jobs):
    query = st.text_input("Search Job Applications", type="search", live=True)
    matches = [
        j for j in jobs if query.lower() in j["job_title"].lower()
    ]
    st.dataframe(
                    matches, hide_index=True,
                    column_config=job_tracker_column_configs                 
                )
job_tracker_column_configs = {
                        "id": None,
                        "company_name":st.column_config.TextColumn(
                            "Company Name",
                        ),
                        "job_title":st.column_config.TextColumn(
                            "Job Title",
                        ),
                        "applied_date":st.column_config.DateColumn(
                            "Applied Date",
                        ),
                        "application_status":st.column_config.SelectboxColumn(
                            "Job Application Status",
                            options=jh.job_statuses
                        ),
                        "job_url":st.column_config.LinkColumn(
                            "Job Post",
                            display_text="View Job Post"
                        ),
                        
                    }  
def show_page_head(title:str,icon:str)->None:
    st.title('Job Applications Tracker')
    st.subheader(title, divider=True ,icon=icon)
