class Vehicle:

    def __init__(self, vehicle_id=None, plate_number="", model=""):
        self.vehicle_id = vehicle_id
        self.plate_number = plate_number
        self.model = model

    @property
    def vehicle_id(self):
        return self._vehicle_id

    @vehicle_id.setter
    def vehicle_id(self, value):
        if value is not None and (type(value) != int or value <= 0):
            raise ValueError("Vehicle ID must be a positive integer.")
        self._vehicle_id = value

    @property
    def plate_number(self):
        return self._plate_number

    @plate_number.setter
    def plate_number(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Plate number cannot be empty.")
        self._plate_number = value.strip().upper()

    @property
    def model(self):
        return self._model

    @model.setter
    def model(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Vehicle model cannot be empty.")
        self._model = value.strip()