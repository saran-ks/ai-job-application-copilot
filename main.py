applications=[]
user_answer="yes"

while user_answer == "yes":

    job_position=input("Please enter the job position: ") 
    company_name=input("Please enter the company name: ") 
    application_status=input("Please enter the application status: ")

    application_entry={"company": company_name, "job_title": job_position, "application_status": application_status}

    applications.append(application_entry)

    user_feedback= input("Do you want to add more job applications? Answer yes or no: ")
    user_answer= user_feedback.lower().strip()

print(applications)
