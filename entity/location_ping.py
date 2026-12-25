from datetime import datetime


class LocationPing:

    def __init__(self, ping_id=None, driver_id=None,
                 latitude=0.0, longitude=0.0, recorded_at=None):

        self.ping_id = ping_id
        self.driver_id = driver_id
        self.latitude = latitude
        self.longitude = longitude
        self.recorded_at = recorded_at

    @property
    def ping_id(self):
        return self._ping_id

    @ping_id.setter
    def ping_id(self, value):
        if value is not None and (type(value) != int or value <= 0):
            raise ValueError("Ping ID must be a positive integer.")
        self._ping_id = value

    @property
    def driver_id(self):
        return self._driver_id

    @driver_id.setter
    def driver_id(self, value):
        if value is not None and (type(value) != int or value <= 0):
            raise ValueError("Driver ID must be a positive integer.")
        self._driver_id = value

    @property
    def latitude(self):
        return self._latitude

    @latitude.setter
    def latitude(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Latitude must be a number.")
        if not -90 <= value <= 90:
            raise ValueError("Latitude must be between -90 and 90.")
        self._latitude = float(value)

    @property
    def longitude(self):
        return self._longitude

    @longitude.setter
    def longitude(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Longitude must be a number.")
        if not -180 <= value <= 180:
            raise ValueError("Longitude must be between -180 and 180.")
        self._longitude = float(value)

    @property
    def recorded_at(self):
        return self._recorded_at

    @recorded_at.setter
    def recorded_at(self, value):
        if value is not None and not isinstance(value, datetime):
            raise ValueError("Recorded time must be a datetime object.")
        self._recorded_at = value