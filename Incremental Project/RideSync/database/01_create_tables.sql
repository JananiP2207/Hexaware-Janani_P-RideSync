
CREATE DATABASE IF NOT EXISTS RideSyncDB;

USE RideSyncDB;

CREATE TABLE Rider (
    RiderID INT AUTO_INCREMENT PRIMARY KEY,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    Phone VARCHAR(15) NOT NULL
);

CREATE TABLE Vehicle (
    VehicleID INT AUTO_INCREMENT PRIMARY KEY,
    PlateNumber VARCHAR(20) NOT NULL,
    Model VARCHAR(50) NOT NULL
);

CREATE TABLE Driver (
    DriverID INT AUTO_INCREMENT PRIMARY KEY,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    VehicleID INT,
    Status VARCHAR(20) NOT NULL DEFAULT 'Offline'
);

CREATE TABLE LocationPing (
    PingID BIGINT AUTO_INCREMENT PRIMARY KEY,
    DriverID INT NOT NULL,
    Latitude DECIMAL(9,6) NOT NULL,
    Longitude DECIMAL(9,6) NOT NULL,
    RecordedAt DATETIME(6) NOT NULL,
    CONSTRAINT fk_locationping_driver
        FOREIGN KEY (DriverID) REFERENCES Driver(DriverID),
    INDEX idx_driver_recordedat (DriverID, RecordedAt)
);

CREATE TABLE Trip (
    TripID INT AUTO_INCREMENT PRIMARY KEY,
    RiderID INT NOT NULL,
    DriverID INT,
    RequestedAt DATETIME(6) NOT NULL,
    MatchedAt DATETIME(6),
    Status VARCHAR(20) NOT NULL DEFAULT 'Requested',
    Fare DECIMAL(10,2),
    CONSTRAINT fk_trip_rider
        FOREIGN KEY (RiderID) REFERENCES Rider(RiderID),
    CONSTRAINT fk_trip_driver
        FOREIGN KEY (DriverID) REFERENCES Driver(DriverID)
);

CREATE TABLE Rating (
    RatingID INT AUTO_INCREMENT PRIMARY KEY,
    TripID INT NOT NULL,
    Stars INT NOT NULL,
    Comment VARCHAR(200),
    CONSTRAINT fk_rating_trip
        FOREIGN KEY (TripID) REFERENCES Trip(TripID),
    CONSTRAINT chk_rating_stars
        CHECK (Stars BETWEEN 1 AND 5)
);

USE RideSyncDB;

SHOW TABLES;
