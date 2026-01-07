-- schema.sql
-- Create tables for Lost Heritage Restoration Project

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Heritage_Site
CREATE TABLE IF NOT EXISTS Heritage_Site (
    Site_ID SERIAL PRIMARY KEY,
    Name VARCHAR(200) NOT NULL,
    Location VARCHAR(200) NOT NULL,
    Historical_Significance TEXT,
    Year_Built INT CHECK (Year_Built > 0),
    Ownership_Type VARCHAR(50) CHECK (Ownership_Type IN ('Government', 'Private', 'Trust'))
);

-- Project_Manager
CREATE TABLE IF NOT EXISTS Project_Manager (
    Manager_ID SERIAL PRIMARY KEY,
    Name VARCHAR(150) NOT NULL,
    Role VARCHAR(100),
    Contact_Info VARCHAR(200),
    Experience_Years INT CHECK (Experience_Years >= 0)
);

-- Restoration_Project
CREATE TABLE IF NOT EXISTS Restoration_Project (
    Project_ID SERIAL PRIMARY KEY,
    Site_ID INT NOT NULL,
    Title VARCHAR(200) NOT NULL,
    Start_Date DATE NOT NULL,
    End_Date DATE,
    Status VARCHAR(20) CHECK (Status IN ('Planned', 'Ongoing', 'Completed')) DEFAULT 'Planned',
    Total_Budget NUMERIC(15,2) DEFAULT 0 CHECK (Total_Budget >= 0),
    Manager_ID INT,
    CONSTRAINT fk_site FOREIGN KEY (Site_ID) REFERENCES Heritage_Site(Site_ID) ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_manager FOREIGN KEY (Manager_ID) REFERENCES Project_Manager(Manager_ID) ON UPDATE CASCADE ON DELETE SET NULL
);

-- Funding_Source
CREATE TABLE IF NOT EXISTS Funding_Source (
    Source_ID SERIAL PRIMARY KEY,
    Name VARCHAR(200) NOT NULL,
    Type VARCHAR(50) CHECK (Type IN ('Government', 'NGO', 'Private Donor', 'International Body')),
    Contact_Info VARCHAR(200),
    Country VARCHAR(100)
);

-- Funding_Allocation
CREATE TABLE IF NOT EXISTS Funding_Allocation (
    Allocation_ID SERIAL PRIMARY KEY,
    Project_ID INT NOT NULL,
    Source_ID INT NOT NULL,
    Amount NUMERIC(15,2) NOT NULL CHECK (Amount > 0),
    Date_Received TIMESTAMP NOT NULL DEFAULT now(),
    Purpose VARCHAR(200),
    CONSTRAINT fk_alloc_project FOREIGN KEY (Project_ID) REFERENCES Restoration_Project(Project_ID) ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_alloc_source FOREIGN KEY (Source_ID) REFERENCES Funding_Source(Source_ID) ON UPDATE CASCADE ON DELETE CASCADE
);

-- Activity
CREATE TABLE IF NOT EXISTS Activity (
    Activity_ID SERIAL PRIMARY KEY,
    Project_ID INT NOT NULL,
    Description TEXT NOT NULL,
    Start_Date DATE NOT NULL,
    End_Date DATE,
    Estimated_Cost NUMERIC(15,2) DEFAULT 0 CHECK (Estimated_Cost >= 0),
    Actual_Cost NUMERIC(15,2) DEFAULT 0 CHECK (Actual_Cost >= 0),
    Progress_Status VARCHAR(20) CHECK (Progress_Status IN ('Not Started', 'Ongoing', 'Completed')) DEFAULT 'Not Started',
    CONSTRAINT fk_activity_project FOREIGN KEY (Project_ID) REFERENCES Restoration_Project(Project_ID) ON UPDATE CASCADE ON DELETE CASCADE
);

-- Contractor
CREATE TABLE IF NOT EXISTS Contractor (
    Contractor_ID SERIAL PRIMARY KEY,
    Name VARCHAR(150) NOT NULL,
    Expertise_Area VARCHAR(100),
    Contact_Info VARCHAR(200),
    License_No VARCHAR(50) UNIQUE
);

-- Assignment
CREATE TABLE IF NOT EXISTS Assignment (
    Assignment_ID SERIAL PRIMARY KEY,
    Contractor_ID INT NOT NULL,
    Activity_ID INT NOT NULL,
    Role VARCHAR(100),
    Hours_Worked INT DEFAULT 0 CHECK (Hours_Worked >= 0),
    Payment_Amount NUMERIC(15,2) DEFAULT 0 CHECK (Payment_Amount >= 0),
    CONSTRAINT fk_assignment_contractor FOREIGN KEY (Contractor_ID) REFERENCES Contractor(Contractor_ID) ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_assignment_activity FOREIGN KEY (Activity_ID) REFERENCES Activity(Activity_ID) ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT unique_contractor_activity UNIQUE (Contractor_ID, Activity_ID)
);
