class Rating:

    def __init__(self, rating_id=None, trip_id=None, stars=0, comment=""):
        self.rating_id = rating_id
        self.trip_id = trip_id
        self.stars = stars
        self.comment = comment

    @property
    def rating_id(self):
        return self._rating_id

    @rating_id.setter
    def rating_id(self, value):
        if value is not None and (type(value) != int or value <= 0):
            raise ValueError("Rating ID must be a positive integer.")
        self._rating_id = value

    @property
    def trip_id(self):
        return self._trip_id

    @trip_id.setter
    def trip_id(self, value):
        if value is not None and (type(value) != int or value <= 0):
            raise ValueError("Trip ID must be a positive integer.")
        self._trip_id = value

    @property
    def stars(self):
        return self._stars

    @stars.setter
    def stars(self, value):
        if type(value) != int or not 1 <= value <= 5:
            raise ValueError("Stars must be an integer between 1 and 5.")
        self._stars = value

    @property
    def comment(self):
        return self._comment

    @comment.setter
    def comment(self, value):
        if not isinstance(value, str):
            raise ValueError("Comment must be text.")
        if len(value) > 200:
            raise ValueError("Comment cannot exceed 200 characters.")
        self._comment = value.strip()