from Person import Person


class Doctor(Person):
    """A class that deals with the Doctor operations - inherits from Person"""

    def __init__(self, first_name, surname, speciality, age=0, mobile='', postcode='', address=''):
        """
        Args:
            first_name (string): First name
            surname (string): Surname
            speciality (string): Doctor's speciality
            age (int): Age of the doctor
            mobile (string): Mobile number
            postcode (string): Postcode
            address (string): Home address
        """
        # Call parent class constructor
        super().__init__(first_name, surname)
        self._speciality = speciality
        self._age = age
        self._mobile = mobile
        self._postcode = postcode
        self._address = address
        self._patients = []
        self._appointments = []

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

    def get_address(self):
        return self._address

    def set_address(self, address):
        self._address = address

    def load_patients_from_file(self, filename='Doctor.txt'):
        """load patients from file"""
        try:
            with open(filename, 'r') as f:
                for line in f:
                    parts = line.strip().split(',')
                    if len(parts) >= 3:
                        self._patients.append((parts[0], parts[1], parts[2]))
        except FileNotFoundError:
            print(f"File {filename} not found")
        except Exception as e:
            print(f"An error occurred: {e}")

    def get_speciality(self):
        return self._speciality

    def set_speciality(self, new_speciality):
        self._speciality = new_speciality

    def get_patients(self):
        return self._patients

    def add_patient(self, patient):
        self._patients.append(patient)

    def get_appointments(self):
        return self._appointments

    def add_appointment(self, appointment):
        self._appointments.append(appointment)

    def get_appointments_by_month(self):
        """Get appointment counts for each month"""
        month_counts = {}
        for appointment in self._appointments:
            month = appointment.get_date().split('-')[1]
            month_counts[month] = month_counts.get(month, 0) + 1
        return month_counts

    def view_patients(self):
        """Display all patients assigned to this doctor"""
        print(f"\n-----Patients Assigned to Dr. {self.full_name()}-----")
        if len(self._patients) == 0:
            print("No patients assigned yet.")
        else:
            print('ID |          Full Name           | Age |    Mobile     | Postcode ')
            for index, patient in enumerate(self._patients):
                print(f'{index+1:3}| {patient.full_name():^28} | {patient.get_age():^3} | {patient.get_mobile():^13} | {patient.get_postcode():^8}')

    def __str__(self):
        return f'{self.full_name():^30}|{self._speciality:^15}'
