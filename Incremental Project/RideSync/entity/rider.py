class Rider:

    def __init__(self, rider_id=None, first_name="", last_name="", phone=""):
        self.rider_id = rider_id
        self.first_name = first_name
        self.last_name = last_name
        self.phone = phone

    @property
    def rider_id(self):
        return self._rider_id

    @rider_id.setter
    def rider_id(self, value):
        if value is not None and (type(value) != int or value <= 0):
            raise ValueError("Rider ID must be a positive integer.")
        self._rider_id = value

    @property
    def first_name(self):
        return self._first_name

    @first_name.setter
    def first_name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("First name cannot be empty.")
        self._first_name = value.strip()

    @property
    def last_name(self):
        return self._last_name

    @last_name.setter
    def last_name(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Last name cannot be empty.")
        self._last_name = value.strip()

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Phone number cannot be empty.")
        self._phone = value.strip()