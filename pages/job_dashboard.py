import streamlit as st
import job_helpers as jh
from ui_helpers import (default_if_no_data_available,job_tracker_column_configs)

st.title('Job Applications Tracker')
st.subheader("Jobs Dashboard", divider=True, icon="📈")

if 'df' in st.session_state:
    if not st.session_state.df.empty: 
        total_jobs_applied = len(st.session_state.df)
        st.session_state["frequency_df"] =jh.get_job_weekly_frequecy(st.session_state.df)
        with st.card("", elevated=True,width="content"):
            st.metric("Total Jobs Applied", total_jobs_applied)
        line_chart_df = jh.get_job_weekly_frequecy(st.session_state.df)
        selected_status = st.segmented_control("Application Status",
                                                jh.job_statuses,
                                                selection_mode="single")
    
        if selected_status:
            filtered_tracker_df = jh.filter_job_tracker_by_status(st.session_state.df,selected_status)
            st.session_state.frequency_df = jh.get_job_weekly_frequecy(st.session_state.df,
                                                                    selected_status)
            st.line_chart(st.session_state.frequency_df)
            if len(filtered_tracker_df)>0:
                st.dataframe(filtered_tracker_df,
                        hide_index=True,
                        column_config=job_tracker_column_configs)
            else:
                st.write(f"There is no application with status: {selected_status}...")  
        else:
            st.line_chart(st.session_state.frequency_df)
            jobs_df =st.session_state.df    
            st.dataframe(jobs_df,
                        hide_index=True,
                        column_config=job_tracker_column_configs)
    else:
        default_if_no_data_available()
else:
    default_if_no_data_available()