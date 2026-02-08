from Doctor import Doctor


class Admin:
    """A class that deals with the Admin operations"""
    def __init__(self, username, password, address = ''):
        """
        Args:
            username (string): Username
            password (string): Password
            address (string, optional): Address Defaults to ''
        """

        self.__username = username
        self.__password = password
        self.__address =  address

    def get_username(self):
        return self.__username

    def get_password(self):
        return self.__password

    def get_address(self):
        return self.__address

    def view(self,a_list):
        """
        print a list
        Args:
            a_list (list): a list of printables
        """
        for index, item in enumerate(a_list):
            print(f'{index+1:3}|{item}')

    def login(self) :
        """
        A method that deals with the login
        Raises:
            Exception: returned when the username and the password ...
                    ... don`t match the data registered
        Returns:
            string: the username
        """
    
        print("-----Login-----")
        #Get the details of the admin

        username = input('Enter the username: ')
        password = input('Enter the password: ')

        # check if the username and password match the registered ones
        if username == self.__username and password == self.__password:
            return True
        else:
            return False

    def find_index(self,index,doctors):
        
            # check that the doctor id exists          
        if index in range(0,len(doctors)):
            
            return True

        # if the id is not in the list of doctors
        else:
            return False
            
    def get_doctor_details(self) :
        """
        Get the details needed to add a doctor
        Returns:
            first_name, surname, speciality, age, mobile, postcode, address
        """
        first_name = input("Enter the doctor's first name: ")
        surname = input("Enter the doctor's surname: ")
        speciality = input("Enter the doctor's speciality: ")
        while True:
            try:
                age = int(input("Enter the doctor's age: "))
                break
            except ValueError:
                print("Please enter a valid age.")
        mobile = input("Enter the doctor's mobile number: ")
        postcode = input("Enter the doctor's postcode: ")
        address = input("Enter the doctor's address: ")
        return first_name, surname, speciality, age, mobile, postcode, address

    def doctor_management(self, doctors):
        """
        A method that deals with registering, viewing, updating, deleting doctors
        Args:
            doctors (list<Doctor>): the list of all the doctors names
        """

        print("-----Doctor Management-----")

        # menu
        print('Choose the operation:')
        print(' 1 - Register')
        print(' 2 - View')
        print(' 3 - Update')
        print(' 4 - Delete')

        op = input('Input:')

        # register
        if op == '1':
            print("-----Register-----")

            # get the doctor details
            print('Enter the doctor\'s details:')
            first_name, surname, speciality, age, mobile, postcode, address = self.get_doctor_details()

            # check if the name is already registered
            name_exists = False
            for doctor in doctors:
                if first_name == doctor.get_first_name() and surname == doctor.get_surname():
                    print('Name already exists.')
                    name_exists = True
                    break
            if not name_exists:
                doctors.append(Doctor(first_name, surname, speciality, age, mobile, postcode, address))
                print('Doctor registered.')

        # View
        elif op == '2':
            print("-----List of Doctors-----")
            print(f"{'ID':<4}|{'Name':<20}|{'Age':<5}|{'Phone':<15}|{'Postcode':<10}|{'Speciality':<20}|{'Assigned Patient':<20}|{'Address':<20}")
            for index, doctor in enumerate(doctors):
                name = doctor.full_name()
                age = doctor.get_age()
                phone = doctor.get_mobile()
                postcode = doctor.get_postcode()
                speciality = doctor.get_speciality()
                patients = doctor.get_patients()
                assigned_patient = patients[0].full_name() if len(patients) > 0 else 'None'
                address = doctor.get_address()
                print(f'{index+1:<4}|{name:<20}|{age:<5}|{phone:<15}|{postcode:<10}|{speciality:<20}|{assigned_patient:<20}|{address:<20}')
            
        # Update
        elif op == '3':
            while True:
                print("-----Update Doctor`s Details-----")
                print('ID |          Full name           |  Speciality')
                self.view(doctors)
                try:
                    index = int(input('Enter the ID of the doctor: ')) - 1
                    doctor_index=self.find_index(index,doctors)
                    if doctor_index!=False:
                
                        break
                        
                    else:
                        print("Doctor not found")

                    
                        # doctor_index is the ID mines one (-1)
                        

                except ValueError: # the entered id could not be changed into an int
                    print('The ID entered is incorrect')

            # menu
            print('Choose the field to be updated:')
            print(' 1 First name')
            print(' 2 Surname')
            print(' 3 Speciality')
            op = int(input('Input: ')) # make the user input lowercase

            #ToDo8
            if op == 1:
                new_first_name = input('Enter the new first name: ')
                doctors[index].set_first_name(new_first_name)
                print('The Update was successful')

            elif op == 2:
                new_surname = input('Enter the new surname: ')
                doctors[index].set_surname(new_surname)
                print('The Update was successful')

            elif op == 3:
                new_speciality = input('Enter the new speciality: ')
                doctors[index].set_speciality(new_speciality)
                print('The Update was successful')

            else:
                print('Invalid operation')

        # Delete
        elif op == '4':
            print("-----Delete Doctor-----")
            print('ID |          Full Name           |  Speciality')
            self.view(doctors)

            doctor_index = int(input('Enter the ID of the doctor to be deleted: '))
            #ToDo9
            if doctor_index >0 and doctor_index <= len(doctors):
                doctor_index = (doctor_index) -1
                del doctors[doctor_index]
                print('Doctor deleted.')
            else:
                print('The id entered was not found.')

        # if the id is not in the list of patients
        else:
            print('Invalid operation choosen. Check your spelling!')


    def view_patient(self, patients):
        """
        print a list of patients
        Args:
            patients (list<Patients>): list of all the active patients
        """
        print("-----View Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode ')
        #ToDo10
        self.view(patients)
        

    def assign_doctor_to_patient(self, patients, doctors):
        """
        Allow the admin to assign a doctor to a patient
        Args:
            patients (list<Patients>): the list of all the active patients
            doctors (list<Doctor>): the list of all the doctors
        """
        print("-----Assign-----")

        print("-----Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode ')
        self.view(patients)

        patient_index = input('Please enter the patient ID: ')

        try:
            # patient_index is the patient ID mines one (-1)
            patient_index = int(patient_index) -1

            # check if the id is not in the list of patients
            if patient_index not in range(len(patients)):
                print('The id entered was not found.')
                return # stop the procedures

        except ValueError: # the entered id could not be changed into an int
            print('The id entered is incorrect')
            return # stop the procedures

        print("-----Doctors Select-----")
        print('Select the doctor that fits these symptoms:')
        patients[patient_index].print_symptoms() # print the patient symptoms

        print('--------------------------------------------------')
        print('ID |          Full Name           |  Speciality   ')
        self.view(doctors)
        doctor_index = input('Please enter the doctor ID: ')

        try:
            # doctor_index is the patient ID mines one (-1)
            doctor_index = int(doctor_index) -1

            # check if the id is in the list of doctors
            if self.find_index(doctor_index,doctors)!=False:
                    
                # link the patients to the doctor and vice versa
                #ToDo11
                patient = patients[patient_index]
                doctor = doctors[doctor_index]

                patient.link(doctor)
                doctor.add_patient(patient)

                
                print('The patient is now assigned to the doctor.')

            # if the id is not in the list of doctors
            else:
                print('The id entered was not found.')

        except ValueError: # the entered id could not be changed into an in
            print('The id entered is incorrect')


    def discharge(self, patients, discharge_patients):
        """
        Allow the admin to discharge a patient when treatment is done
        Args:
            patients (list<Patients>): the list of all the active patients
            discharge_patients (list<Patients>): the list of all the non-active patients
        """
        print("-----Discharge Patient-----")

        patient_index = input('Please enter the patient ID: ')

        #ToDo12
        if patient_index.isdigit():
            patient_index = int(patient_index) - 1

            if patient_index in range(len(patients)):
                discharged_patient = patients.pop(patient_index)
                discharge_patients.append(discharged_patient)
                print('Patient discharged successfully.')
            elif(patient_index is str):
                print('Enter a valid number.')
            else:
                print('The id entered was not found.')

        

    def view_discharge(self, discharged_patients):
        """
        Prints the list of all discharged patients
        Args:
            discharge_patients (list<Patients>): the list of all the non-active patients
        """

        print("-----Discharged Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode ')
        #ToDo13
        self.view(discharged_patients)

    def view_patients_basic(self, patients):
        """
        Print patient information with all details
        Args:
            patients (list<Patients>): list of all the active patients
        """
        print("-----View Patients-----")
        print(f"{'ID':<4}|{'Name':<20}|{'Age':<5}|{'Phone':<15}|{'Postcode':<10}|{'Symptoms':<20}|{'Assigned Doctor':<20}|{'Appt Month':<12}|{'Address':<15}")
        months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
        for index, patient in enumerate(patients):
            name = patient.full_name()
            age = patient.get_age()
            phone = patient.get_mobile()
            postcode = patient.get_postcode()
            illness = patient.get_illness_type()
            doctor = patient.get_doctor()
            appt_month = months[index % 12]
            address = postcode
            print(f'{index+1:<4}|{name:<20}|{age:<5}|{phone:<15}|{postcode:<10}|{illness:<20}|{doctor:<20}|{appt_month:<12}|{address:<15}')

    def view_full_details(self, patients, discharged_patients, doctors):
        """
        Display submenu for viewing full details of doctors, patients, and discharged patients
        """
        print("\n-----View Full Details-----")
        print("Choose the option:")
        print(" 1 - View Doctor Details")
        print(" 2 - View Full Patients Details")
        print(" 3 - View Full Discharged Patient Details")
        
        op = input("Option: ")
        
        if op == '1':
            self.view_doctor_full_details(doctors)
        elif op == '2':
            self.view_patients_full_details(patients)
        elif op == '3':
            self.view_discharged_full_details(discharged_patients)
        else:
            print("Invalid option. Please try again.")

    def view_doctor_full_details(self, doctors):
        """
        Display full doctor details in tabular format
        """
        print("\n-----View Doctors (Full Details)-----")
        print(f"{'ID':<4}|{'Name':<20}|{'Age':<5}|{'Phone':<15}|{'Postcode':<10}|{'Speciality':<20}|{'Assigned Patient':<20}|{'Address':<20}")
        for index, doctor in enumerate(doctors):
            name = doctor.full_name()
            age = doctor.get_age()
            phone = doctor.get_mobile()
            postcode = doctor.get_postcode()
            speciality = doctor.get_speciality()
            patients = doctor.get_patients()
            assigned_patient = patients[0].full_name() if len(patients) > 0 else 'None'
            address = doctor.get_address()
            print(f'{index+1:<4}|{name:<20}|{age:<5}|{phone:<15}|{postcode:<10}|{speciality:<20}|{assigned_patient:<20}|{address:<20}')

    def view_patients_full_details(self, patients):
        """
        Display full patient details in tabular format matching the image
        """
        print("\n-----View Patients (Full Details)-----")
        print(f"{'ID':<4}|{'Name':<20}|{'Age':<5}|{'Phone':<15}|{'Postcode':<10}|{'Symptoms':<20}|{'Assigned Doctor':<20}|{'Appt Month':<12}|{'Address':<15}")
        months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
        for index, patient in enumerate(patients):
            name = patient.full_name()
            age = patient.get_age()
            phone = patient.get_mobile()
            postcode = patient.get_postcode()
            illness = patient.get_illness_type()
            doctor = patient.get_doctor()
            appt_month = months[index % 12]
            address = postcode
            print(f'{index+1:<4}|{name:<20}|{age:<5}|{phone:<15}|{postcode:<10}|{illness:<20}|{doctor:<20}|{appt_month:<12}|{address:<15}')

    def view_discharged_full_details(self, discharged_patients):
        """
        Display full discharged patient details in tabular format
        """
        print("\n-----View Discharged Patients (Full Details)-----")
        print(f"{'ID':<4}|{'Name':<20}|{'Age':<5}|{'Phone':<15}|{'Postcode':<10}|{'Symptoms':<20}|{'Assigned Doctor':<20}|{'Discharged Month':<16}|{'Address':<15}")
        months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
        for index, patient in enumerate(discharged_patients):
            name = patient.full_name()
            age = patient.get_age()
            phone = patient.get_mobile()
            postcode = patient.get_postcode()
            illness = patient.get_illness_type()
            doctor = patient.get_doctor()
            discharged_month = months[index % 12]
            address = postcode
            print(f'{index+1:<4}|{name:<20}|{age:<5}|{phone:<15}|{postcode:<10}|{illness:<20}|{doctor:<20}|{discharged_month:<16}|{address:<15}')

    def update_details(self):
        """
        Allows the user to update and change username, password and address
        """

        print('Choose the field to be updated:')
        print(' 1 Username')
        print(' 2 Password')
        print(' 3 Address')
        op = int(input('Input: '))

        if op == 1:
            #ToDo14
            username = input('Enter the new username: ')
            self.__username=username

        elif op == 2:
            password = input('Enter the new password: ')
            # validate the password
            if password == input('Enter the new password again: '):
                self.__password = password

        elif op == 3:
            #ToDo15
            address = input('Enter the new address: ')
            self.__address=address

        else:
            #ToDo16
            print('Invalid selection.')

    def relocate_patient(self,patients,doctors):
        print("-----Relocate Patient to another Doctor-----")
        print("Id |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode ")
        self.view(patients)

        patient_index = input('Please enter the patient ID: ')  
        try:
            patient_index = int(patient_index) -1
            if patient_index>=0 and patient_index<len(patients):
                 print('ID |          Full Name           |  Speciality   ')
                 self.view(doctors)
                 doctor_index= input('Please enter the new doctor ID: ')
                 doctor_index = int(doctor_index) -1
                 if doctor_index>=0 and doctor_index< len(doctors):
                     patients[patient_index].link(doctors[doctor_index])
                     doctors[doctor_index].add_patient(patients[patient_index])
                     print('Patient relocated successfully.')
        except ValueError:
            print('The id entered is incorrect')

    def management_report(self, doctors, patients):
        """Display comprehensive management report"""
        print("\n" + "="*50)
        print("         MANAGEMENT REPORT")
        print("="*50)
        
        # Total number of doctors
        print(f"\n1. Total number of doctors: {len(doctors)}")
        
        # Total number of patients
        print(f"2. Total number of patients: {len(patients)}")
        
        # Total patients per doctor
        print("\n3. Patients per Doctor:")
        print("-"*40)
        for doctor in doctors:
            count = 0
            for patient in patients:
                if patient.get_doctor() == doctor.full_name():
                    count += 1
            print(f"   Dr. {doctor.full_name()}: {count} patient(s)")
        
        # Appointments per month per doctor
        print("\n4. Appointments per Month per Doctor:")
        print("-"*40)
        for doctor in doctors:
            print(f"   Dr. {doctor.full_name()}:")
            month_counts = doctor.get_appointments_by_month()
            if month_counts:
                for month, count in month_counts.items():
                    print(f"      {month}: {count} appointment(s)")
            else:
                print("No appointments recorded") 
        
        # Patients by illness type
        print("\n5. Patients by Illness Type:")
        print("-"*40)
        illness_counts = {}
        for patient in patients:
            illness = patient.get_illness_type()
            illness_counts[illness] = illness_counts.get(illness, 0) + 1
        for illness, count in illness_counts.items():
            print(f"   {illness}: {count} patient(s)")
        
        print("\n" + "="*50)

    def group_by_family(self, patients):
        """Group patients by family surname"""
        print("\n-----Patients Grouped by Family-----")
        families = {}
        for patient in patients:
            full_name = patient.full_name()  
            name_parts = full_name.split()    
            surname = name_parts[1]           
           
            if surname not in families:
                families[surname] = []
            
           
            families[surname].append(patient)
        
       
        for surname in families:
            print(f"\n{surname} Family:")
        
            for patient in families[surname]:
                print(f"  - {patient.full_name()}")
