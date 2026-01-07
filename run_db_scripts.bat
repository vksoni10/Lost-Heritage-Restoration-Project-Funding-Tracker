@echo off
echo Running SQL scripts on PostgreSQL...

set PGPASSWORD=Postgres

echo Running schema.sql...
psql -h localhost -p 5432 -U heritage_user -d heritage_restoration -f schema.sql

echo Running procedures_triggers.sql...
psql -h localhost -p 5432 -U heritage_user -d heritage_restoration -f procedures_triggers.sql

echo Running sample_data.sql...
psql -h localhost -p 5432 -U heritage_user -d heritage_restoration -f sample_data.sql

echo All SQL scripts executed.
pause
