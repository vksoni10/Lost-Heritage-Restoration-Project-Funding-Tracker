# Lost Heritage Restoration Project Funding Tracker

The **Lost Heritage Restoration Project Funding Tracker** is a database-driven web application developed to manage and monitor heritage restoration projects, their funding sources, project activities, contractors, and overall project progress. The project demonstrates the complete application of Database Systems concepts from design to implementation using PostgreSQL and Flask.

The primary objective of this project is to design a robust relational database system that ensures data integrity while supporting real-world operations related to heritage restoration. The system automates project funding management, activity tracking, contractor assignments, and progress calculation through structured database logic and a dynamic user interface.

## Technology Stack

The technology stack used in this project includes PostgreSQL as the relational database management system, Python with the Flask framework for backend development, psycopg2 for database connectivity, and HTML, CSS, and Bootstrap 5 for the frontend user interface. The project is developed and tested on a Windows environment.

## Database Design

The database design is based on an Entity-Relationship model comprising the entities **Heritage_Site**, **Restoration_Project**, **Project_Manager**, **Funding_Source**, **Funding_Allocation**, **Activity**, **Contractor**, and **Assignment**.

Relationships implemented in the database include:
- One-to-many relationship between heritage sites and restoration projects
- One-to-many relationship between projects and activities
- Many-to-many relationship between projects and funding sources
- Many-to-many relationship between activities and contractors

These relationships are implemented using foreign keys and associative tables.

All database tables are created with primary keys, foreign keys, NOT NULL constraints, UNIQUE constraints, and CHECK constraints to maintain data consistency and referential integrity. The schema is implemented in the `schema.sql` file.

## PL/pgSQL Implementation

Advanced database logic is implemented using PL/pgSQL in the `procedures_triggers.sql` file. This includes:
- A function `get_project_completion` that calculates the percentage completion of a project based on completed activities
- A procedure `add_funding` that inserts funding records and automatically updates the total project budget
- Triggers that automate business rules such as updating project budgets, validating activity costs, and automatically recording activity completion dates

## Complex SQL Queries

The project includes multiple complex SQL queries involving nested queries, GROUP BY, HAVING clauses, and multi-table JOINs. These queries are used to generate reports such as:
- Total funding received per project
- Contractor payment summaries
- Projects with multiple activities
- Heritage sites with ongoing restoration projects

## Backend Implementation

The backend is implemented using Flask, with database connectivity handled through psycopg2 connection pooling. All database operations are centralized in the `queries.py` file, which contains SQL statements for Create, Read, Update, and Delete operations across all entities. The `app.py` file defines Flask routes that connect frontend forms to backend database logic.

## Frontend Interface

The frontend interface is designed using Bootstrap 5 to ensure a clean, responsive, and user-friendly experience. The application provides dynamic pages for managing heritage sites, projects, funding, activities, and contractors. All user interactions are immediately reflected in the PostgreSQL database, demonstrating full CRUD functionality.

## How to Run the Project (Windows)

1. Install Python dependencies using the `requirements.txt` file  
2. Create a PostgreSQL database named `HeritageRestoration`  
3. Configure database credentials in the `.env` file  
4. Execute database scripts using `run_db_scripts.bat`  
5. Start the Flask server using `flask run`  
6. Open the application in a browser at `http://127.0.0.1:5000`

## Demonstration Video

A six-minute demonstration video accompanies the project, explaining the database schema, stored procedures and triggers, complex SQL queries, and live CRUD operations through the web interface.

## Conclusion

This project fulfills all evaluation criteria for the Database Systems Design Project, including ER modeling, relational mapping, PL/pgSQL implementation, complex SQL queries, and GUI development. It successfully integrates theoretical database concepts with practical implementation, demonstrating a strong understanding of relational database design, SQL programming, and full-stack application development.

## Author

**Vansh Kumar Soni**  
Database Systems Design Project
