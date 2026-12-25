class Driver:

    VALID_STATUSES = ["Offline", "Online", "OnTrip"]

    def __init__(self, driver_id=None, first_name="", last_name="",
                 vehicle_id=None, status="Offline"):

        self.driver_id = driver_id
        self.first_name = first_name
        self.last_name = last_name
        self.vehicle_id = vehicle_id
        self.status = status

    @property
    def driver_id(self):
        return self._driver_id

    @driver_id.setter
    def driver_id(self, value):
        if value is not None and (type(value) != int or value <= 0):
            raise ValueError("Driver ID must be a positive integer.")
        self._driver_id = value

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
    def vehicle_id(self):
        return self._vehicle_id

    @vehicle_id.setter
    def vehicle_id(self, value):
        if value is not None and (type(value) != int or value <= 0):
            raise ValueError("Vehicle ID must be a positive integer.")
        self._vehicle_id = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in self.VALID_STATUSES:
            raise ValueError("Status must be Offline, Online or OnTrip.")
        self._status = value