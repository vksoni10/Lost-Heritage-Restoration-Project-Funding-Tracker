# app/queries.py

from .db import query, call_sql


# -----------------------
# HERITAGE SITES
# -----------------------
def get_sites():
    return query(
        "SELECT Site_ID, Name, Location, Historical_Significance, Year_Built, Ownership_Type "
        "FROM Heritage_Site ORDER BY Site_ID",
        fetchall=True
    )


def get_site(site_id):
    return query(
        "SELECT Site_ID, Name, Location, Historical_Significance, Year_Built, Ownership_Type "
        "FROM Heritage_Site WHERE Site_ID = %s",
        (site_id,), fetchone=True
    )


def add_site(name, location, significance, year_built, ownership):
    query(
        "INSERT INTO Heritage_Site (Name, Location, Historical_Significance, Year_Built, Ownership_Type) "
        "VALUES (%s, %s, %s, %s, %s)",
        (name, location, significance, year_built, ownership),
        commit=True
    )


def update_site(site_id, name, location, significance, year_built, ownership):
    query(
        "UPDATE Heritage_Site SET Name=%s, Location=%s, Historical_Significance=%s, "
        "Year_Built=%s, Ownership_Type=%s WHERE Site_ID=%s",
        (name, location, significance, year_built, ownership, site_id),
        commit=True
    )


def delete_site(site_id):
    query("DELETE FROM Heritage_Site WHERE Site_ID=%s", (site_id,), commit=True)


# -----------------------
# PROJECTS
# -----------------------
def get_projects():
    return query(
        "SELECT Project_ID, Site_ID, Title, Start_Date, End_Date, Status, Total_Budget, Manager_ID "
        "FROM Restoration_Project ORDER BY Project_ID",
        fetchall=True
    )


def get_project(project_id):
    return query(
        "SELECT Project_ID, Site_ID, Title, Start_Date, End_Date, Status, Total_Budget, Manager_ID "
        "FROM Restoration_Project WHERE Project_ID=%s",
        (project_id,), fetchone=True
    )


def add_project(site_id, title, start, end, status, budget, manager):
    query(
        "INSERT INTO Restoration_Project (Site_ID, Title, Start_Date, End_Date, Status, Total_Budget, Manager_ID) "
        "VALUES (%s, %s, %s, %s, %s, %s, %s)",
        (site_id, title, start, end, status, budget, manager),
        commit=True
    )


def update_project(project_id, site_id, title, start, end, status, budget, manager):
    query(
        "UPDATE Restoration_Project SET Site_ID=%s, Title=%s, Start_Date=%s, End_Date=%s, "
        "Status=%s, Total_Budget=%s, Manager_ID=%s WHERE Project_ID=%s",
        (site_id, title, start, end, status, budget, manager, project_id),
        commit=True
    )


def delete_project(project_id):
    query("DELETE FROM Restoration_Project WHERE Project_ID=%s", (project_id,), commit=True)


def get_funding_by_project(project_id):
    return query(
        "SELECT Allocation_ID, Source_ID, Amount, Date_Received, Purpose "
        "FROM Funding_Allocation WHERE Project_ID=%s ORDER BY Allocation_ID",
        (project_id,), fetchall=True
    )


def get_activities_by_project(project_id):
    return query(
        "SELECT Activity_ID, Project_ID, Description, Start_Date, End_Date, Estimated_Cost, "
        "Actual_Cost, Progress_Status FROM Activity WHERE Project_ID=%s ORDER BY Activity_ID",
        (project_id,), fetchall=True
    )


# Call the PL/pgSQL function get_project_completion
def run_get_project_completion(project_id):
    return query("SELECT get_project_completion(%s)", (project_id,), fetchone=True)


# -----------------------
# FUNDING SOURCES
# -----------------------
def get_funding_sources():
    return query(
        "SELECT Source_ID, Name, Type, Contact_Info, Country "
        "FROM Funding_Source ORDER BY Source_ID",
        fetchall=True
    )


def add_funding_source(name, type_, contact, country):
    query(
        "INSERT INTO Funding_Source (Name, Type, Contact_Info, Country) "
        "VALUES (%s, %s, %s, %s)",
        (name, type_, contact, country),
        commit=True
    )


def call_add_funding(project_id, source_id, amount, purpose):
    query(
        "CALL add_funding(%s, %s, %s, %s)",
        (project_id, source_id, amount, purpose),
        commit=True
    )


def delete_funding(allocation_id):
    query(
        "DELETE FROM Funding_Allocation WHERE Allocation_ID=%s",
        (allocation_id,), commit=True
    )


# -----------------------
# ACTIVITIES
# -----------------------
def add_activity(project_id, desc, start, end, est_cost, actual_cost, status):
    query(
        "INSERT INTO Activity (Project_ID, Description, Start_Date, End_Date, "
        "Estimated_Cost, Actual_Cost, Progress_Status) "
        "VALUES (%s, %s, %s, %s, %s, %s, %s)",
        (project_id, desc, start, end, est_cost, actual_cost, status),
        commit=True
    )


def update_activity(activity_id, project_id, desc, start, end, est_cost, actual_cost, status):
    query(
        "UPDATE Activity SET Project_ID=%s, Description=%s, Start_Date=%s, "
        "End_Date=%s, Estimated_Cost=%s, Actual_Cost=%s, Progress_Status=%s "
        "WHERE Activity_ID=%s",
        (project_id, desc, start, end, est_cost, actual_cost, status, activity_id),
        commit=True
    )


def delete_activity(activity_id):
    query("DELETE FROM Activity WHERE Activity_ID=%s", (activity_id,), commit=True)


# -----------------------
# CONTRACTORS & ASSIGNMENTS
# -----------------------
def get_contractors():
    return query(
        "SELECT Contractor_ID, Name, Expertise_Area, Contact_Info, License_No "
        "FROM Contractor ORDER BY Contractor_ID",
        fetchall=True
    )


def add_contractor(name, expertise, contact, license_no):
    query(
        "INSERT INTO Contractor (Name, Expertise_Area, Contact_Info, License_No) "
        "VALUES (%s, %s, %s, %s)",
        (name, expertise, contact, license_no),
        commit=True
    )


def get_assignments():
    return query(
        "SELECT Assignment_ID, Contractor_ID, Activity_ID, Role, Hours_Worked, Payment_Amount "
        "FROM Assignment ORDER BY Assignment_ID",
        fetchall=True
    )


def add_assignment(contractor_id, activity_id, role, hours_worked, payment_amount):
    query(
        "INSERT INTO Assignment (Contractor_ID, Activity_ID, Role, Hours_Worked, Payment_Amount) "
        "VALUES (%s, %s, %s, %s, %s)",
        (contractor_id, activity_id, role, hours_worked, payment_amount),
        commit=True
    )


def delete_assignment(assignment_id):
    query(
        "DELETE FROM Assignment WHERE Assignment_ID=%s",
        (assignment_id,), commit=True
    )
