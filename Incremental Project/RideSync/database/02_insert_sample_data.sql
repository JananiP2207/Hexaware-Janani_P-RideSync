USE RideSyncDB;

INSERT INTO Rider (FirstName, LastName, Phone) VALUES
('Arun', 'Kumar', '9876500001'),
('Priya', 'Sharma', '9876500002'),
('Rahul', 'Raj', '9876500003'),
('Sneha', 'Devi', '9876500004'),
('Vijay', 'Kumar', '9876500005'),
('Anitha', 'Ravi', '9876500006'),
('Karthik', 'Mohan', '9876500007'),
('Divya', 'Sundar', '9876500008'),
('Suresh', 'Babu', '9876500009'),
('Meena', 'Lakshmi', '9876500010');

INSERT INTO Vehicle (PlateNumber, Model) VALUES
('TN01AB1001', 'Hyundai i20'),
('TN01AB1002', 'Maruti Swift'),
('TN01AB1003', 'Honda City'),
('TN01AB1004', 'Tata Nexon'),
('TN01AB1005', 'Hyundai Creta'),
('TN01AB1006', 'Maruti Baleno'),
('TN01AB1007', 'Toyota Innova'),
('TN01AB1008', 'Kia Seltos'),
('TN01AB1009', 'Tata Altroz'),
('TN01AB1010', 'Honda Amaze');

INSERT INTO Driver
(FirstName, LastName, VehicleID, Status) VALUES
('Ajay', 'Kumar', 1, 'Available'),
('Bala', 'Krishnan', 2, 'Available'),
('Charan', 'Raj', 3, 'Available'),
('Dinesh', 'Kumar', 4, 'Offline'),
('Ezhil', 'Ravi', 5, 'Available'),
('Farhan', 'Ali', 6, 'Available'),
('Gokul', 'Nathan', 7, 'Offline'),
('Hari', 'Prasad', 8, 'Available'),
('Imran', 'Khan', 9, 'Available'),
('Jeeva', 'Mohan', 10, 'Offline');

INSERT INTO LocationPing
(DriverID, Latitude, Longitude, RecordedAt)

WITH RECURSIVE PingSequence AS (
    SELECT 1 AS n

    UNION ALL

    SELECT n + 1
    FROM PingSequence
    WHERE n < 200
)

SELECT
    MOD(n - 1, 10) + 1,
    10.900000 + (n * 0.000100),
    76.900000 + (n * 0.000100),
    DATE_SUB(CURRENT_TIMESTAMP(6), INTERVAL n SECOND)

FROM PingSequence;

INSERT INTO Trip
(RiderID, DriverID, RequestedAt, MatchedAt, Status, Fare)
VALUES
(1, 1, NOW(6) - INTERVAL 30 MINUTE, NOW(6) - INTERVAL 25 MINUTE, 'Completed', 150.00),
(2, 2, NOW(6) - INTERVAL 28 MINUTE, NOW(6) - INTERVAL 23 MINUTE, 'Completed', 180.00),
(3, 3, NOW(6) - INTERVAL 26 MINUTE, NOW(6) - INTERVAL 21 MINUTE, 'Completed', 120.00),
(4, 4, NOW(6) - INTERVAL 24 MINUTE, NOW(6) - INTERVAL 19 MINUTE, 'Completed', 200.00),
(5, 5, NOW(6) - INTERVAL 22 MINUTE, NOW(6) - INTERVAL 17 MINUTE, 'Completed', 250.00),
(6, 6, NOW(6) - INTERVAL 20 MINUTE, NOW(6) - INTERVAL 15 MINUTE, 'Completed', 160.00),
(7, 7, NOW(6) - INTERVAL 18 MINUTE, NOW(6) - INTERVAL 13 MINUTE, 'Completed', 190.00),
(8, 8, NOW(6) - INTERVAL 16 MINUTE, NOW(6) - INTERVAL 11 MINUTE, 'Completed', 220.00),
(9, 9, NOW(6) - INTERVAL 14 MINUTE, NOW(6) - INTERVAL 9 MINUTE, 'Completed', 140.00),
(10, 10, NOW(6) - INTERVAL 12 MINUTE, NOW(6) - INTERVAL 7 MINUTE, 'Completed', 175.00);

INSERT INTO Rating (TripID, Stars, Comment) VALUES
(11, 5, 'Excellent service'),
(12, 4, 'Good experience'),
(13, 5, 'Very comfortable ride'),
(14, 3, 'Average service'),
(15, 5, 'Friendly driver'),
(16, 4, 'Smooth journey'),
(17, 5, 'Excellent driving'),
(18, 4, 'Good experience'),
(19, 3, 'Could be better'),
(20, 5, 'Great service');

SELECT 'Rider' AS TableName, COUNT(*) AS TotalRecords FROM Rider
UNION ALL
SELECT 'Vehicle', COUNT(*) FROM Vehicle
UNION ALL
SELECT 'Driver', COUNT(*) FROM Driver
UNION ALL
SELECT 'LocationPing', COUNT(*) FROM LocationPing
UNION ALL
SELECT 'Trip', COUNT(*) FROM Trip
UNION ALL
SELECT 'Rating', COUNT(*) FROM Rating;