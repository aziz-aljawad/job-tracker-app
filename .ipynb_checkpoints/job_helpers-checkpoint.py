import pandas as pd

#Create New Dictionary for a Job Application
def create_new_job_application_dict(id,company_name,job_title,applied_date,application_status,job_url):
    return   dict( id = id, company_name = company_name, job_title = job_title, applied_date = applied_date, application_status = application_status, job_url = job_url)
# Create New DF with Job Application
def create_new_job_tracker_df_with_application(job_application):
    return pd.DataFrame([job_application])
# Add New Row(s) to existing  DF
def add_new_job_application(job_tracker_df,job_application):
    new_application =pd.DataFrame([job_application])
    updated_job_tracker = pd.concat([job_tracker_df,new_application])
    return updated_job_tracker
def update_job_application_status():
    pass
def combine_2_job_trackers(job_tracker1,job_tracker2):
    combined_df = pd.concat([job_tracker1, job_tracker2], ignore_index=True)
    combined_df = combined_df.drop_duplicates(subset=['id'],keep='first')
    return combined_df
def convert_to_csv(job_tracker_df):
    return job_tracker_df.to_csv(index=False).encode("utf-8")

def get_job_tracker_by_status(job_tracker_df,application_status):
    return job_tracker_df[job_tracker_df["application_status"] == application_status]

job_statuses = ["Applied", "Interviewing", "Rejected","Offer"]
