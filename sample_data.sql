-- sample_data.sql
-- Insert sample data

-- Managers
INSERT INTO Project_Manager (Name, Role, Contact_Info, Experience_Years) VALUES
('Asha Patel', 'Conservation Architect', 'asha@example.org', 12),
('Rahul Mehra', 'Project Coordinator', 'rahul@example.org', 7);

-- Sites
INSERT INTO Heritage_Site (Name, Location, Historical_Significance, Year_Built, Ownership_Type) VALUES
('Old Fort', 'Jaipur, Rajasthan, India', '14th century fort of regional importance', 1400, 'Government'),
('River Temple', 'Varanasi, Uttar Pradesh, India', 'Riverside temple with murals', 1600, 'Trust');

-- Projects
INSERT INTO Restoration_Project (Site_ID, Title, Start_Date, End_Date, Status, Total_Budget, Manager_ID) VALUES
(1, 'Old Fort Structural Restoration', '2025-01-10', NULL, 'Ongoing', 500000.00, 1),
(2, 'River Temple Mural Conservation', '2025-03-15', NULL, 'Planned', 150000.00, 2);

-- Funding Sources
INSERT INTO Funding_Source (Name, Type, Contact_Info, Country) VALUES
('Ministry of Culture', 'Government', 'culture@gov.in', 'India'),
('Global Heritage Fund', 'International Body', 'contact@ghf.org', 'USA'),
('Heritage Friends Trust', 'NGO', 'info@hft.org', 'India');

-- Funding Allocations
INSERT INTO Funding_Allocation (Project_ID, Source_ID, Amount, Date_Received, Purpose) VALUES
(1, 1, 300000.00, now() - INTERVAL '30 days', 'Main structural works'),
(1, 2, 100000.00, now() - INTERVAL '20 days', 'Masonry and documentation'),
(2, 3, 50000.00, now() - INTERVAL '10 days', 'Mural cleaning');

-- Activities
INSERT INTO Activity (Project_ID, Description, Start_Date, End_Date, Estimated_Cost, Actual_Cost, Progress_Status) VALUES
(1, 'Masonry repair of east wall', '2025-02-01', NULL, 200000.00, 150000.00, 'Ongoing'),
(1, 'Drainage re-routing', '2025-02-15', NULL, 50000.00, 0.00, 'Not Started'),
(2, 'Mural cleaning trial', '2025-04-01', NULL, 20000.00, 0.00, 'Not Started');

-- Contractors
INSERT INTO Contractor (Name, Expertise_Area, Contact_Info, License_No) VALUES
('Heritage Masonry Co.', 'Stone masonry', 'masonry@contractors.com', 'LIC-001'),
('ConserveArts', 'Mural conservation', 'art@conserve.com', 'LIC-002');

-- Assignments
INSERT INTO Assignment (Contractor_ID, Activity_ID, Role, Hours_Worked, Payment_Amount) VALUES
(1, 1, 'Lead', 500, 120000.00),
(2, 3, 'Specialist', 120, 20000.00);
