# Imports
from Admin import Admin
from Doctor import Doctor
from Patient import Patient



def main():
    """The main function to be ran when the program runs"""
    
    # Load data from files
    admin, doctors, patients, discharged_patients = load_data()

    # Admin login loop
    while True:
        if admin.login():
            break
        else:
            print('Incorrect username or password.')
            retry = input('Enter again? (Y/N): ').lower()
            if retry != 'y' and retry != 'yes':
                print('Thanks for Using our program!')
                return
        

    # Main menu loop
    running = True
    while running:
        print('\n--- Admin Menu ---')
        print('Choose the operation:')
        print(' 1- Register/view/update/delete doctor')
        print(' 2- Discharge patients')
        print(' 3- View Patients')
        print(' 4- Full Detail View')
        print(' 5- Assign doctor to a patient')
        print(' 6- Update admin details')
        print(' 7- Relocate patient to another doctor')
        print(' 8- View management report')
        print(' 9- Group patients by family') 
        print(' 10- Quit')

        op = input('Option: ')

        if op == '1':
            admin.doctor_management(doctors)
        elif op == '2':
            admin.view_patient(patients)
            while True:
                op = input('Do you want to discharge a patient(Y/N):').lower()
                if op == 'yes' or op == 'y':
                    admin.discharge(patients, discharged_patients)
                elif op == 'no' or op == 'n':
                    break
                else:
                    print('Please answer by yes or no.')
        elif op == '3':
            admin.view_patients_basic(patients)
        elif op == '4':
            admin.view_full_details(patients, discharged_patients, doctors)
        elif op == '5':
            admin.assign_doctor_to_patient(patients, doctors)
        elif op == '6':
            admin.update_details()
        elif op == '7':
            admin.relocate_patient(patients, doctors)
        elif op == '8':
            admin.management_report(doctors, patients)
        elif op == '9':
            admin.group_by_family(patients)
        elif op == '10':
            print('Thanks for Using our program!')
            running = False
        else:
            print('Wrong option. Please,try again')



def load_data():
    """Load all data from txt files"""
    doctors = []
    patients = []
    discharged_patients = []
    admin = None
    
    # Load doctors
    try:
        with open('data/Doctor.txt', 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) >= 7:
                    doctors.append(Doctor(parts[0], parts[1], parts[2], int(parts[3]), parts[4], parts[5], parts[6]))
                elif len(parts) >= 3:
                    doctors.append(Doctor(parts[0], parts[1], parts[2]))
    except FileNotFoundError:
        doctors = []
    
    # Load patients
    try:
        with open('data/Patient.txt', 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) >= 5:
                    pat = Patient(parts[0], parts[1], int(parts[2]), parts[3], parts[4])
                    if len(parts) >= 6 and parts[5] != 'None':
                        pat.link(parts[5])
                    if len(parts) >= 7:
                        pat.set_illness_type(parts[6])
                    patients.append(pat)
    except FileNotFoundError:
        patients = []
    
    # Load discharged patients
    try:
        with open('data/Discharged_Patient.txt', 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) >= 5:
                    pat = Patient(parts[0], parts[1], int(parts[2]), parts[3], parts[4])
                    if len(parts) >= 6 and parts[5] != 'None':
                        pat.link(parts[5])
                    discharged_patients.append(pat)
    except FileNotFoundError:
        discharged_patients = [] 
    
    # Load admin
    try:
        with open('data/Admin.txt', 'r') as f:
            line = f.readline().strip()
            parts = line.split(',')
            if len(parts) >= 3:
                admin = Admin(parts[0], parts[1], parts[2])
    except FileNotFoundError:
        admin = Admin('admin', '123', 'B1 1AB')
    
    if admin is None:
        admin = Admin('admin', '123', 'B1 1AB')
    
    return admin, doctors, patients, discharged_patients

if __name__ == '__main__':
    main()

