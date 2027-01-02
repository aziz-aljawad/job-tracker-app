import pandas as pd
import ast
import requests
import os
from dotenv import load_dotenv

load_dotenv()

job_statuses = ["Applied", "Interviewing", "Rejected","Offer"]

JOBS_COLUMNS = ['id','company_name','job_title','application_status','applied_date','job_url']
RAW_NAUKRIGULF_COLUMNS = ['companyName', 'createdTs', 'description', 'id', 'image',
       'jobHighlights', 'location', 'naukrigulfUrl', 'title',
       'experience.maximum', 'experience.minimum']
CLEANED_NAUKRIGULF_COLUMNS  = [ 'job_title','company_name', 'created_datetime', 'description', 'job_highlights',
       'location', 'job_url',  'required_experience']     
def init_df():
    empty_df = pd.DataFrame(columns=JOBS_COLUMNS)
    return empty_df

#Create New Dictionary for a Job Application
def create_new_job_application_dict(id,company_name,job_title,applied_date,application_status,job_url):
    return   dict( id = id, company_name = company_name, job_title = job_title, applied_date = applied_date, application_status = application_status, job_url = job_url)

# Create New DF with Job Application
def create_new_job_tracker_df_with_application(job_application):
    return pd.DataFrame([job_application])

# Add a new row to existing  DF
def add_new_job_application(job_tracker_df,job_application):
    
    new_application = pd.DataFrame([job_application])
    updated_job_tracker = pd.concat([job_tracker_df,new_application])
    return updated_job_tracker

# Add new rows to existing  DF
def combine_2_job_trackers(job_tracker1,job_tracker2):
    combined_df = pd.concat([job_tracker1, job_tracker2], ignore_index=True)
    combined_df = combined_df.drop_duplicates(subset=['id'],keep='first')
    return combined_df

# Convert DF to CSV
def convert_to_csv(job_tracker_df):
    return job_tracker_df.to_csv(index=False).encode("utf-8")

# Filter DF by Application Status
def filter_job_tracker_by_status(job_tracker_df,application_status):
    return job_tracker_df[job_tracker_df["application_status"] == application_status]

# Get Weekly Frequency of Job Applications
def get_job_weekly_frequecy(jobs_df,application_status="default"):
    jobs_df["applied_date"] = pd.to_datetime(jobs_df["applied_date"] )
    if application_status == "default":
        jobs_df=jobs_df.rename(columns={"id":"jobs_count"})
        return jobs_df.resample('W',on="applied_date")["jobs_count"].count()
    else:
        jobs_df = jobs_df[jobs_df["application_status"] == application_status]
        jobs_df = jobs_df.rename(columns={"id":"jobs_count"})
        return jobs_df.resample('W',on="applied_date")["jobs_count"].count()

# get Naukrigulf Portal Raw DF from API
def get_Naukrigulf_portal_raw_df(query,location):
    #TODO: Change this line on streamlit to use st.secrets
    JOB_PORTAL_API_KEY =os.getenv("JOB_PORTAL_API_KEY")
    
    url = "https://jobs-api14.p.rapidapi.com/v2/naukrigulf/search"

    querystring = {"location":f"{location}","query":f"{query}","sortType":"relevance","datePosted":"week"}
    if JOB_PORTAL_API_KEY is None:
        raise ValueError("JOB_PORTAL_API_KEY is not set. Please set the environment variable.")
    headers = {
	"x-rapidapi-key": f"{JOB_PORTAL_API_KEY}",
	"x-rapidapi-host": "jobs-api14.p.rapidapi.com"
    }
    response = requests.get(url, headers=headers, params=querystring)
    response_body = response.json()
    requests_remaining = response.headers["X-RateLimit-Requests-Remaining"]
    requests_monthly_limit = response.headers["X-RateLimit-Requests-Limit"]
    naukrigulf_job_data = response_body["data"]
    naukrigulf_job_df_raw = pd.json_normalize(naukrigulf_job_data)
    # Add requests_monthly_limit to raw df
    naukrigulf_job_df_raw['requests_remaining'] = requests_remaining
    naukrigulf_job_df_raw['requests_monthly_limit'] = requests_monthly_limit
    required_columns = set(RAW_NAUKRIGULF_COLUMNS) - {'id'}
    are_required_columns_part_of_df = required_columns.issubset(naukrigulf_job_df_raw.columns)
    if not are_required_columns_part_of_df:
        raise ValueError(f'No data found matching your search.')
    return naukrigulf_job_df_raw
def get_clean_naukrigulf_df(raw_df):
    #init df
    clean_df = raw_df
    # rename columns
    clean_df = clean_df.rename(columns={'companyName':'company_name','naukrigulfUrl':'job_url','title':'job_title'})
    # The job_highlights was a list inside a string, so modified to get the actual list instead of a string 
    clean_df['job_highlights'] = clean_df['jobHighlights'].apply(lambda jh: ast.literal_eval(jh.strip()) if isinstance(jh, str) and jh.strip() else jh)
    # drop the id 
    clean_df = clean_df.drop(columns=['id'])
    # drop the image 
    clean_df =clean_df.drop(columns=['image'])
    # create required experience description column
    clean_df['required_experience'] = clean_df.apply(lambda row: f' {row['experience.minimum']} to {row['experience.maximum']} years',axis=1)
    # Create a datetime column from unix timestamp
    clean_df['created_datetime'] = pd.to_datetime(clean_df["createdTs"],unit='s')
    # drop createdTs
    clean_df =clean_df.drop(columns=['createdTs'])
    # drop jobHighlights
    clean_df =clean_df.drop(columns=['jobHighlights'])
    # drop experience.minimum
    clean_df =clean_df.drop(columns=['experience.minimum'])
    # drop experience.maximum
    clean_df =clean_df.drop(columns=['experience.maximum'])
    return clean_df