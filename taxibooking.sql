-- Create the database if it does not exist
CREATE DATABASE IF NOT EXISTS taxi_booking;

-- -- Use the newly created database
USE taxi_booking;
drop table users;
-- Create users table
CREATE TABLE users (
id INT AUTO_INCREMENT PRIMARY KEY, -- Unique identifier for each user
email VARCHAR(50),                 -- Email address of the user
username VARCHAR(100),             -- Username of the user
phone_number VARCHAR(50),          -- Phone number of the user
password VARCHAR(50)               -- Password of the user
);
ALTER TABLE bookings DROP FOREIGN KEY fk_driver;
drop table drivers;
-- Create drivers table
CREATE TABLE drivers (
id INT AUTO_INCREMENT PRIMARY KEY, -- Unique identifier for each driver
email VARCHAR(50),                 -- Email address of the driver
username VARCHAR(100) UNIQUE,      -- Username of the driver (unique)
phone_number VARCHAR(50),          -- Phone number of the driver
password VARCHAR(50)               -- Password of the driver
);
drop table bookings;
-- Create the bookings table
CREATE TABLE bookings (
id INT AUTO_INCREMENT PRIMARY KEY, -- Unique identifier for each booking
name VARCHAR(100) NOT NULL,        -- Name of the customer making the booking
pickup_location VARCHAR(255) NOT NULL, -- Pickup location
dropoff_location VARCHAR(255) NOT NULL, -- Dropoff location
time VARCHAR(50) NOT NULL,         -- Time for the booking (could be DATETIME, but kept as VARCHAR for simplicity)
booking_date DATE NOT NULL,        -- Booking date (new column for storing the date of booking)
driver_username VARCHAR(50) NULL,  -- Driver assigned to the booking
status ENUM('pending','assigned', 'completed') DEFAULT 'pending', -- Status of the booking
 CONSTRAINT fk_driver FOREIGN KEY (driver_username) REFERENCES drivers(username) -- Foreign key constraint
 );
 ALTER TABLE bookings ADD COLUMN status ENUM('pending', 'assigned', 'completed') DEFAULT 'pending';
-- Show the structure of the users table
SELECT * FROM bookings WHERE `status` = 'pending';
DROP TABLE IF EXISTS bookings;

CREATE TABLE bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    pickup_location VARCHAR(255) NOT NULL,
    dropoff_location VARCHAR(255) NOT NULL,
    time VARCHAR(50) NOT NULL,
    booking_date DATE NOT NULL,
    driver_username VARCHAR(50) NULL,
	status ENUM('pending', 'assigned', 'completed') NOT NULL DEFAULT 'pending',
    CONSTRAINT fk_driver FOREIGN KEY (driver_username) REFERENCES drivers(username)
);
UPDATE bookings SET status = 'pending' WHERE status IS NULL;
ALTER TABLE bookings MODIFY COLUMN status ENUM('pending', 'assigned', 'completed') NOT NULL DEFAULT 'pending';
select*from bookings;
select*from users;
select*from users;
UPDATE bookings SET status='completed' WHERE id=your_booking_id;
DESCRIBE bookings;
drop table bookings;
-- Drop the existing bookings table if it exists
DROP TABLE IF EXISTS bookings;

-- Create the bookings table with a VARCHAR column for status instead of ENUM
CREATE TABLE bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,                   -- Unique identifier for each booking
    name VARCHAR(100) NOT NULL,                          -- Customer name
    pickup_location VARCHAR(255) NOT NULL,               -- Pickup location
    dropoff_location VARCHAR(255) NOT NULL,              -- Dropoff location
    time VARCHAR(50) NOT NULL,                           -- Time of the booking
    booking_date DATE NOT NULL,                          -- Date of the booking
    driver_username VARCHAR(50) NULL,                    -- Driver assigned to the booking
    status VARCHAR(20) NOT NULL DEFAULT 'pending',       -- Status column as VARCHAR instead of ENUM
    CONSTRAINT fk_driver FOREIGN KEY (driver_username) REFERENCES drivers(username) -- Foreign key to drivers table
);

DESCRIBE bookings;