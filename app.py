import streamlit as st
page = st.navigation(
    [
        st.Page("pages/log_application.py", title="Log Application", icon="📝"),
        st.Page("pages/update_status.py", title="Update Status", icon="🔄"),
        st.Page("pages/job_dashboard.py", title="Job Dashboard", icon="📈"),
        st.Page("pages/view_all.py", title="View All", icon="🗃️"),
        st.Page("pages/job_portals.py", title="Job Portals", icon="🔎"),
        st.Page("pages/interviews.py",title="Interviews", icon="🤝"),
        st.Page("pages/ai_career_coach.py", title="AI Career Coach", icon="🎯"),
        st.Page("pages/playground.py", title="Playground", icon="🎮")
    ],
    position='sidebar',
    expanded=False,
)
st.set_page_config(
    layout="wide",
    initial_sidebar_state="collapsed",
)
page.run()
