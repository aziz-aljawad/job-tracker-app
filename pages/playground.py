import streamlit as st
import pandas as pd
import job_helpers as jh
import ui_helpers as uh

# In here , the rules are simple, you write any code you want 
# to test and run it in the playground. You can also use the helper functions from job_helpers.py and ui_helpers.py

# TODO: Use this code to order the columns in the dataframe.

# df = pd.DataFrame({
#     "ID": [101, 102, 103],
#     "Name": ["Alice", "Bob", "Charlie"],
#     "Role": ["Admin", "User", "Editor"],
#     "Salary": [90000, 75000, 80000]
# })

# Display 'Name' first, then 'Role', then 'ID' (hiding 'Salary')
# st.dataframe(
#     df,
#     column_order=["Salary", "Name", "Role", "ID"],
#     hide_index=True
# )

log_interview_details_tab,update_interview_status_tab,interview_dashboard_tab=st.tabs(['Log Interview Details','Update Interview Status','Interview Dashboard'])

with log_interview_details_tab:
    st.write('Log Interview Tab')
    with st.form('log_interviews',clear_on_submit=True,enter_to_submit=False):
        job_title = st.text_input("Job Title:",required=True)
        company_name = st.text_input("Company Name: ",required=True)
        company_website_link =st.text_input("Company Website Link:")
        contact_name = st.text_input("Contact Person Name:" ,required=True)
        contact_email = st.text_input("Contact Person Email:", required=False)
        intreview_type = st.selectbox("Interview Type:",options=["In-person","Online"],required=True)
        interview_schedule = st.datetime_input("Upcoming Interview Schedule:",value="now",required=False)
        interviw_status =st.selectbox("Interview Status",options=["First Interview",
                                                                  "Second Interview",
                                                                  "Pending Schedule",
                                                                  "In Review",
                                                                  "Rejected"],required=True)
        google_maps_link =st.text_input("Google Maps link:",required=False)
        interview_link = st.text_input("Online Interview link:",required=False,type="url")
        Other_links1 =st.text_input("Other Links 1",type="url",required=False)
        Other_links2 =st.text_input("Other Links 2",type="url",required=False)
        Other_links3 =st.text_input("Other Links 3",type="url",required=False)
        submitted =st.form_submit_button()
    if submitted:
        st.write("Form is submitted.")

with update_interview_status_tab:
    st.write('Update Interview')
with interview_dashboard_tab:
    st.write('Interview Dashboard')

