from Person import Person


class Patient(Person):
    """Patient class - inherits from Person"""

    def __init__(self, first_name, surname, age, mobile, postcode, illness_type='General'):
        """
        Args:
            first_name (string): First name
            surname (string): Surname
            age (int): Age
            mobile (string): the mobile number
            postcode (string): postcode
            illness_type (string): Type of illness
        """
        # Call parent class constructor
        super().__init__(first_name, surname)
        self._age = age
        self._mobile = mobile
        self._postcode = postcode
        self._doctor = 'None'
        self._symptoms = ['Fever', 'Cough', 'Headache', 'Fatigue']
        self._illness_type = illness_type

    def load_patients_from_file(self, filename='Patient.txt'):
        """load patients from file"""
        patients = []
        try:
            with open(filename, 'r') as f:
                for line in f:
                    parts = line.strip().split(',')
                    if len(parts) >= 5:
                        pat = Patient(parts[0], parts[1], int(parts[2]), parts[3], parts[4])
                        if len(parts) >= 6 and parts[5] != 'None':
                            pat.link(parts[5])
                        patients.append(pat)
        except FileNotFoundError:
            print(f"File {filename} not found")
        except Exception as e:
            print(f"An error occurred: {e}")
        return patients

    def get_doctor(self):
        return self._doctor

    def link(self, doctor):
        """Args: doctor: the doctor object or full name string"""
        if hasattr(doctor, 'full_name'):
            self._doctor = doctor.full_name()
        else:
            self._doctor = doctor

    def get_age(self):
        return self._age

    def set_age(self, age):
        self._age = age

    def get_mobile(self):
        return self._mobile

    def set_mobile(self, mobile):
        self._mobile = mobile

    def get_postcode(self):
        return self._postcode

    def set_postcode(self, postcode):
        self._postcode = postcode

    def get_illness_type(self):
        return self._illness_type

    def set_illness_type(self, illness_type):
        self._illness_type = illness_type

    def print_symptoms(self):
        print("Symptoms:")
        for symptom in self._symptoms:
            print(f'- {symptom}')

    def view_doctor(self):
        """Display the assigned doctor for this patient"""
        print(f"\n-----Assigned Doctor to {self.full_name()}-----")
        if self._doctor == 'None':
            print("No doctor assigned yet.")
        else:
            print(f"The doctor assigned to you is: {self._doctor}")

    def __str__(self):
        return f'{self.full_name():^30}|{self._doctor:^30}|{self._age:^5}|{self._mobile:^15}|{self._postcode:^10}'
