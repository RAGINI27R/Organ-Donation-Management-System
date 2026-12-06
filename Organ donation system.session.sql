-- Donor Table
CREATE TABLE donatorsCREATE DATABASE organ_donation_system;
USE organ_donation_system; (
    donor_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    blood_group VARCHAR(5),
    organ VARCHAR(50),
    location VARCHAR(100),
    status VARCHAR(50) -- Alive / Deceased
);

-- Hospital Table
CREATE TABLE hospitals (
    hospital_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    location VARCHAR(100)
);

-- Recipient Table
CREATE TABLE recipients (
    recipient_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    blood_group VARCHAR(5),
    organ_needed VARCHAR(50),
    hospital_id INT,
    FOREIGN KEY (hospital_id) REFERENCES hospitals(hospital_id)
);

-- Organ Matching Table (Traceability)
CREATE TABLE organ_matches (
    match_id INT AUTO_INCREMENT PRIMARY KEY,
    donor_id INT,
    recipient_id INT,
    organ VARCHAR(50),
    match_date DATE,
    FOREIGN KEY (donor_id) REFERENCES donors(donor_id),
    FOREIGN KEY (recipient_id) REFERENCES recipients(recipient_id)
);