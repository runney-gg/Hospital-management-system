class Person:
    """A base class for all people in the hospital system (Doctor, Patient, etc.)"""

    def __init__(self, first_name, surname):
        """
        Args:
            first_name (string): First name
            surname (string): Surname
        """
        self._first_name = first_name
        self._surname = surname

    def get_first_name(self):
        """Returns the first name"""
        return self._first_name

    def set_first_name(self, first_name):
        """Sets the first name"""
        self._first_name = first_name

    def get_surname(self):
        """Returns the surname"""
        return self._surname

    def set_surname(self, surname):
        """Sets the surname"""
        self._surname = surname

    def full_name(self):
        """Returns the full name (first name + surname)"""
        return f'{self._first_name} {self._surname}'

    def __str__(self):
        return self.full_name()
