import streamlit as st
import datetime as dt
import job_helpers as jh
import ui_helpers as uh
st.title('Job Applications Tracker')
st.subheader("View All", divider=True,icon="🗃️")

if 'df' in st.session_state:    
    jobs_df = st.session_state.df
    jobs = jobs_df.loc[:, jobs_df.columns != 'id'].to_dict("records")
    uh.show_job_applications(jobs)
    exported_jobs_df = st.session_state.df
    csv = jh.convert_to_csv(exported_jobs_df)
    col1, col2,col3 = st.columns(3)
    with col1:
        if st.button("Edit"):
            st.switch_page("pages/update_status.py")
    with col2:
        st.download_button(
            label="Export Full Job Data",
            data=csv,
            file_name=f"job_tracker_{dt.datetime.now().strftime("%Y_%m_%d_%H%M%S")}.csv",
            mime="text/csv",
            icon=":material/download:",
        )
        if st.button("Log a new Job"):
            st.switch_page("pages/log_application.py")    
else:
    uh.default_if_no_data_available()