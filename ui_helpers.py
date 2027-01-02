import uuid

import streamlit as st
import job_helpers as jh
import time
import pandas as pd
import datetime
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

@st.fragment
def selectable_table(data: pd.DataFrame):
    event = st.dataframe(
        data,
        on_select="rerun",
        selection_mode="single-row",
        hide_index=True,
    )

    if event.selection.rows:
        row = data.iloc[event.selection.rows[0]]
        st.markdown(f"### Details for {row['job_title']}")
        row_text = "\n".join(f"{col}: {val}" for col, val in row.items())
        st.text(row_text)
        if st.button("Add to Tracker"):
            if 'df' not in st.session_state:
                st.session_state['df']= jh.init_df()
            st.text(row)
            # st.session_state.df = jh.add_job_to_tracker(st.session_state.df, row)
            job_dict = dict(
                            id=uuid.uuid4(),
                            job_title=row['job_title'],
                            company_name=row['company_name'],
                            applied_date=datetime.datetime.now(),
                            application_status='applied',
                            job_url=row['job_url'])
            st.session_state.df = jh.add_new_job_application(st.session_state.df, job_dict)
            show_succes_message("Job has been added to the tracker successfully!",3)
    else:
        st.text("Click a row above to view its details.")
