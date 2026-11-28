import sys

def menu_view():
    print("==AI Application Copilot==")
    print(" 1. Add Application")
    print(" 2. View my applications")
    print(" 3. Exit")
    menu_selection= input("Select Choice: ").strip()
    return menu_selection


def menu(menu_selection,applications):

    if menu_selection == "1":
            job_position=input("Please enter the job position: ") 
            company_name=input("Please enter the company name: ") 
            application_status=input("Please enter the application status: ")

            application_entry={"company": company_name, "job_title": job_position, "application_status": application_status}

            applications.append(application_entry)

    elif menu_selection == "2":
        if len(applications) == 0:
            print("No job applications added. Kindly add new job applications")
        else:
            print(applications)

    elif menu_selection == "3":
        print("Exiting.......")
        sys.exit()

    else:
         print("Invalid Choice. Please try again with the choices given")


applications=[]

while True:
    menu_selection=menu_view()
    menu(menu_selection, applications)

