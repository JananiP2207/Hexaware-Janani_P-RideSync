from datetime import datetime


class Trip:

    VALID_STATUSES = [
        "Requested",
        "Matched",
        "Started",
        "Completed",
        "Cancelled"
    ]

    def __init__(self, trip_id=None, rider_id=None, driver_id=None,
                 requested_at=None, matched_at=None,
                 status="Requested", fare=None):

        self.trip_id = trip_id
        self.rider_id = rider_id
        self.driver_id = driver_id
        self.requested_at = requested_at
        self.matched_at = matched_at
        self.status = status
        self.fare = fare

    @property
    def trip_id(self):
        return self._trip_id

    @trip_id.setter
    def trip_id(self, value):
        if value is not None and (type(value) != int or value <= 0):
            raise ValueError("Trip ID must be a positive integer.")
        self._trip_id = value

    @property
    def rider_id(self):
        return self._rider_id

    @rider_id.setter
    def rider_id(self, value):
        if value is not None and (type(value) != int or value <= 0):
            raise ValueError("Rider ID must be a positive integer.")
        self._rider_id = value

    @property
    def driver_id(self):
        return self._driver_id

    @driver_id.setter
    def driver_id(self, value):
        if value is not None and (type(value) != int or value <= 0):
            raise ValueError("Driver ID must be a positive integer.")
        self._driver_id = value

    @property
    def requested_at(self):
        return self._requested_at

    @requested_at.setter
    def requested_at(self, value):
        if value is not None and not isinstance(value, datetime):
            raise ValueError("Requested time must be a datetime object.")
        self._requested_at = value

    @property
    def matched_at(self):
        return self._matched_at

    @matched_at.setter
    def matched_at(self, value):
        if value is not None and not isinstance(value, datetime):
            raise ValueError("Matched time must be a datetime object.")
        self._matched_at = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in self.VALID_STATUSES:
            raise ValueError("Invalid trip status.")
        self._status = value

    @property
    def fare(self):
        return self._fare

    @fare.setter
    def fare(self, value):
        if value is not None:
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError("Fare must be a number.")
            if value < 0:
                raise ValueError("Fare cannot be negative.")
        self._fare = value