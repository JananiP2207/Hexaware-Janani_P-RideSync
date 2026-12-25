-- Test a valid recordUSE RideSyncDB;
INSERT INTO Rider (FirstName, LastName, Phone)
VALUES ('Test', 'Valid', '9876500091');

-- Test a duplicate Primary Key
SELECT * FROM Rider
ORDER BY RiderID DESC
LIMIT 1;

-- error
INSERT INTO Rider
(RiderID, FirstName, LastName, Phone)
VALUES
(21, 'Test', 'Duplicate', '9876500092');

-- Test NULL Primary Key
INSERT INTO Rider
(RiderID, FirstName, LastName, Phone)
VALUES
(NULL, 'Test', 'Null', '9876500093');

-- Test 2 – Foreign Key Constraint
-- valid 
INSERT INTO LocationPing
(DriverID, Latitude, Longitude, RecordedAt)
VALUES
(1, 11.016800, 76.955800, NOW(6));

-- Invalid Foreign Key
INSERT INTO LocationPing
(DriverID, Latitude, Longitude, RecordedAt)
VALUES
(9999, 11.016800, 76.955800, NOW(6));

-- verify
SELECT *
FROM LocationPing
ORDER BY PingID DESC
LIMIT 2;

-- check constraint
-- Test a valid rating
INSERT INTO Rating (TripID, Stars, Comment)
VALUES (11, 5, 'Valid rating test');

-- Test a invalid rating
INSERT INTO Rating (TripID, Stars, Comment)
VALUES (12, 6, 'Invalid rating test');

-- Verify the valid record
SELECT *
FROM Rating
ORDER BY RatingID DESC
LIMIT 3;

-- test the DEFAULT value
INSERT INTO Driver
(FirstName, LastName, VehicleID)
VALUES
('Test', 'Default', NULL);

-- Verify the result
SELECT DriverID, FirstName, LastName, Status
FROM Driver
WHERE FirstName = 'Test'
AND LastName = 'Default';

-- test an explicitly supplied value
INSERT INTO Driver
(FirstName, LastName, VehicleID, Status)
VALUES
('Test', 'Available', NULL, 'Available');

-- verify:
SELECT DriverID, FirstName, LastName, Status
FROM Driver
WHERE FirstName = 'Test';

-- NOT NULL Constraint
-- Test a valid record
INSERT INTO Rider (FirstName, LastName, Phone)
VALUES ('Test', 'NotNull', '9876500094');

-- Test an invalid record
INSERT INTO Rider (FirstName, LastName, Phone)
VALUES (NULL, 'Invalid', '9876500095');

-- test another mandatory field
INSERT INTO Rider (FirstName, LastName, Phone)
VALUES ('Test', NULL, '9876500096');