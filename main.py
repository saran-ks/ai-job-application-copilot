applications=[]
job_position=input("Please enter the job position: ") 
company_name=input("Please enter the company name: ") 
application_status=input("Please enter the application status: ")

application_entry={"company": company_name, "job_title": job_position, "application_status": application_status}

#print(application_entry)

applications.append(application_entry)

print(applications)