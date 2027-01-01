import streamlit as st
import pandas as pd
import job_helpers as jh
import ui_helpers as uh

import pandas as pd
import streamlit as st

ng_df =pd.read_csv("job_portals_data/naukri_gulf_data.csv")


# 1. Enable single-row selection on the dataframe
portal_jobs = st.dataframe(
    ng_df,
    on_select="rerun",
    selection_mode="single-row",
    hide_index=True,
)

# 2. Check if a row is selected and extract its index
selected_rows = portal_jobs.selection.rows

if selected_rows:
    row_idx = selected_rows[0]
    selected_record = ng_df.iloc[row_idx]
    st.text(
        f""" 
        Job Title: {selected_record['title']}
        Company Name: {selected_record['companyName']}
        Location: {selected_record['location']}
        Description:
        {selected_record['description']}
    """
    )
else:
    st.text("Click a row above to view details.")
