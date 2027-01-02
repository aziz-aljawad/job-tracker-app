import streamlit as st
import job_helpers as jh
import ui_helpers as uh
st.title('Job Applications Tracker')
st.subheader("Update Status", divider=True ,icon="🔄")

# TODO: Add Data Editor


if 'df' in st.session_state:
    if not st.session_state.df.empty:
        editor_df =st.session_state.df
        edited_data= st.data_editor(editor_df,
                    hide_index=True,
                    column_config=uh.job_tracker_column_configs,
                    disabled=[col for col in jh.JOBS_COLUMNS if col!="application_status" ])
        if st.button("save"):
            st.session_state.df = edited_data
            uh.show_succes_message("Data has been updated successfully!",3)
            st.switch_page("pages/view_all.py")
    else:
        uh.default_if_no_data_available()
else:
    uh.default_if_no_data_available()        