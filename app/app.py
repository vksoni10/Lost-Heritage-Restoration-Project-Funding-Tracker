# app/app.py
import os
from flask import Flask, render_template, request, redirect, url_for, flash
from dotenv import load_dotenv

from .db import init_db_pool, query
from . import queries
from .forms import safe_int, safe_decimal, safe_str

load_dotenv()

def create_app():
    app = Flask(__name__, template_folder='templates', static_folder='static')
    app.secret_key = os.getenv('FLASK_SECRET_KEY', 'dev-secret-key')
    init_db_pool()
    return app

app = create_app()

@app.route('/')
def index():
    projects = queries.get_projects()
    sites = queries.get_sites()
    return render_template('index.html', projects=projects, sites=sites)

# ---------------- Sites CRUD ----------------
@app.route('/sites')
def sites():
    sites = queries.get_sites()
    return render_template('sites.html', sites=sites)

@app.route('/sites/<int:site_id>')
def site_detail(site_id):
    site = queries.get_site(site_id)
    projects = query("SELECT Project_ID, Title, Status FROM Restoration_Project WHERE Site_ID = %s ORDER BY Project_ID", (site_id,), fetchall=True)
    return render_template('site_detail.html', site=site, projects=projects)

@app.route('/sites/add', methods=['POST'])
def add_site():
    name = safe_str(request.form.get('name'))
    location = safe_str(request.form.get('location'))
    hist = safe_str(request.form.get('historical_significance'))
    year_built = safe_int(request.form.get('year_built'))
    ownership = safe_str(request.form.get('ownership_type'))
    if not name or not location:
        flash('Name and location are required', 'danger')
        return redirect(url_for('sites'))
    try:
        queries.add_site(name, location, hist, year_built, ownership)
        flash('Site added successfully', 'success')
    except Exception as e:
        flash(f'Error adding site: {e}', 'danger')
    return redirect(url_for('sites'))

@app.route('/sites/<int:site_id>/edit', methods=['POST'])
def edit_site(site_id):
    name = safe_str(request.form.get('name'))
    location = safe_str(request.form.get('location'))
    hist = safe_str(request.form.get('historical_significance'))
    year_built = safe_int(request.form.get('year_built'))
    ownership = safe_str(request.form.get('ownership_type'))
    try:
        queries.update_site(site_id, name, location, hist, year_built, ownership)
        flash('Site updated', 'success')
    except Exception as e:
        flash(f'Error updating site: {e}', 'danger')
    return redirect(url_for('site_detail', site_id=site_id))

@app.route('/sites/<int:site_id>/delete', methods=['POST'])
def delete_site(site_id):
    try:
        queries.delete_site(site_id)
        flash('Site deleted', 'success')
    except Exception as e:
        flash(f'Error deleting site: {e}', 'danger')
    return redirect(url_for('sites'))

# ---------------- Projects CRUD ----------------
@app.route('/projects')
def projects():
    projects = queries.get_projects()
    sites = queries.get_sites()
    managers = query("SELECT Manager_ID, Name FROM Project_Manager ORDER BY Manager_ID", fetchall=True)
    return render_template('projects.html', projects=projects, sites=sites, managers=managers)

@app.route('/projects/<int:project_id>')
def project_detail(project_id):
    project = queries.get_project(project_id)
    activities = queries.get_activities_by_project(project_id)
    funding = queries.get_funding_by_project(project_id)
    completion = queries.run_get_project_completion(project_id)
    completion_pct = completion[0] if completion and completion[0] is not None else 0
    sources = queries.get_funding_sources()
    return render_template('project_detail.html', project=project, activities=activities, funding=funding, completion=completion_pct, sources=sources)


@app.route('/projects/add', methods=['POST'])
def add_project():
    site_id = safe_int(request.form.get('site_id'))
    title = safe_str(request.form.get('title'))
    start_date = request.form.get('start_date')
    end_date = request.form.get('end_date') or None
    status = safe_str(request.form.get('status')) or 'Planned'
    total_budget = safe_decimal(request.form.get('total_budget'))
    manager_id = safe_int(request.form.get('manager_id'))
    if not site_id or not title or not start_date:
        flash('Site, title and start date required', 'danger')
        return redirect(url_for('projects'))
    try:
        queries.add_project(site_id, title, start_date, end_date, status, total_budget, manager_id)
        flash('Project added', 'success')
    except Exception as e:
        flash(f'Error adding project: {e}', 'danger')
    return redirect(url_for('projects'))

@app.route('/projects/<int:project_id>/edit', methods=['POST'])
def edit_project(project_id):
    site_id = safe_int(request.form.get('site_id'))
    title = safe_str(request.form.get('title'))
    start_date = request.form.get('start_date')
    end_date = request.form.get('end_date') or None
    status = safe_str(request.form.get('status'))
    total_budget = safe_decimal(request.form.get('total_budget'))
    manager_id = safe_int(request.form.get('manager_id'))
    try:
        queries.update_project(project_id, site_id, title, start_date, end_date, status, total_budget, manager_id)
        flash('Project updated', 'success')
    except Exception as e:
        flash(f'Error updating project: {e}', 'danger')
    return redirect(url_for('project_detail', project_id=project_id))

@app.route('/projects/<int:project_id>/delete', methods=['POST'])
def delete_project(project_id):
    try:
        queries.delete_project(project_id)
        flash('Project deleted', 'success')
    except Exception as e:
        flash(f'Error deleting project: {e}', 'danger')
    return redirect(url_for('projects'))

# ---------------- Funding ----------------
@app.route('/funding')
def funding():
    sources = queries.get_funding_sources()
    projects = queries.get_projects()
    return render_template('funding.html', sources=sources, projects=projects)

@app.route('/funding/source/add', methods=['POST'])
def add_source():
    name = safe_str(request.form.get('name'))
    type_ = safe_str(request.form.get('type'))
    contact = safe_str(request.form.get('contact'))
    country = safe_str(request.form.get('country'))
    if not name:
        flash('Name required', 'danger')
        return redirect(url_for('funding'))
    try:
        queries.add_funding_source(name, type_, contact, country)
        flash('Source added', 'success')
    except Exception as e:
        flash(f'Error adding source: {e}', 'danger')
    return redirect(url_for('funding'))

@app.route('/funding/add', methods=['POST'])
def add_funding():
    project_id = safe_int(request.form.get('project_id'))
    source_id = safe_int(request.form.get('source_id'))
    amount = safe_decimal(request.form.get('amount'))
    purpose = safe_str(request.form.get('purpose'))
    if not project_id or not source_id or amount <= 0:
        flash('Project, source and positive amount required', 'danger')
        return redirect(url_for('funding'))
    try:
        queries.call_add_funding(project_id, source_id, amount, purpose)
        flash('Funding recorded and project budget updated', 'success')
    except Exception as e:
        flash(f'Failed to add funding: {e}', 'danger')
    return redirect(url_for('funding'))

@app.route('/funding/<int:allocation_id>/delete', methods=['POST'])
def delete_funding(allocation_id):
    try:
        queries.delete_funding(allocation_id)
        flash('Funding allocation deleted', 'success')
    except Exception as e:
        flash(f'Error deleting allocation: {e}', 'danger')
    return redirect(url_for('funding'))

# ---------------- Activities ----------------
@app.route('/activities')
def activities():
    activities = query("SELECT a.Activity_ID, a.Project_ID, a.Description, a.Start_Date, a.End_Date, a.Estimated_Cost, a.Actual_Cost, a.Progress_Status, rp.Title FROM Activity a JOIN Restoration_Project rp ON a.Project_ID = rp.Project_ID ORDER BY a.Activity_ID", fetchall=True)
    projects = queries.get_projects()
    return render_template('activities.html', activities=activities, projects=projects)

@app.route('/activities/add', methods=['POST'])
def add_activity():
    project_id = safe_int(request.form.get('project_id'))
    description = safe_str(request.form.get('description'))
    start_date = request.form.get('start_date')
    end_date = request.form.get('end_date') or None
    est_cost = safe_decimal(request.form.get('estimated_cost'))
    actual_cost = safe_decimal(request.form.get('actual_cost'))
    progress_status = safe_str(request.form.get('progress_status')) or 'Not Started'
    if not project_id or not description or not start_date:
        flash('Project, description and start date required', 'danger')
        return redirect(url_for('activities'))
    try:
        queries.add_activity(project_id, description, start_date, end_date, est_cost, actual_cost, progress_status)
        flash('Activity added', 'success')
    except Exception as e:
        flash(f'Error adding activity: {e}', 'danger')
    return redirect(url_for('activities'))

@app.route('/activities/<int:activity_id>/edit', methods=['POST'])
def edit_activity(activity_id):
    project_id = safe_int(request.form.get('project_id'))
    description = safe_str(request.form.get('description'))
    start_date = request.form.get('start_date')
    end_date = request.form.get('end_date') or None
    est_cost = safe_decimal(request.form.get('estimated_cost'))
    actual_cost = safe_decimal(request.form.get('actual_cost'))
    progress_status = safe_str(request.form.get('progress_status'))
    try:
        queries.update_activity(activity_id, project_id, description, start_date, end_date, est_cost, actual_cost, progress_status)
        flash('Activity updated', 'success')
    except Exception as e:
        flash(f'Error updating activity: {e}', 'danger')
    return redirect(url_for('activities'))

@app.route('/activities/<int:activity_id>/delete', methods=['POST'])
def delete_activity(activity_id):
    try:
        queries.delete_activity(activity_id)
        flash('Activity deleted', 'success')
    except Exception as e:
        flash(f'Error deleting activity: {e}', 'danger')
    return redirect(url_for('activities'))

# ---------------- Contractors & Assignments ----------------
@app.route('/contractors')
def contractors():
    contractors = queries.get_contractors()
    assignments = queries.get_assignments()
    activities = query("SELECT Activity_ID, Description FROM Activity ORDER BY Activity_ID", fetchall=True)
    return render_template('contractors.html', contractors=contractors, assignments=assignments, activities=activities)

@app.route('/contractors/add', methods=['POST'])
def add_contractor():
    name = safe_str(request.form.get('name'))
    expertise = safe_str(request.form.get('expertise'))
    contact = safe_str(request.form.get('contact'))
    license_no = safe_str(request.form.get('license_no'))
    if not name:
        flash('Name required', 'danger')
        return redirect(url_for('contractors'))
    try:
        queries.add_contractor(name, expertise, contact, license_no)
        flash('Contractor added', 'success')
    except Exception as e:
        flash(f'Error adding contractor: {e}', 'danger')
    return redirect(url_for('contractors'))

@app.route('/assignment/add', methods=['POST'])
def add_assignment():
    contractor_id = safe_int(request.form.get('contractor_id'))
    activity_id = safe_int(request.form.get('activity_id'))
    role = safe_str(request.form.get('role'))
    hours_worked = safe_int(request.form.get('hours_worked')) or 0
    payment_amount = safe_decimal(request.form.get('payment_amount')) or 0.0
    try:
        queries.add_assignment(contractor_id, activity_id, role, hours_worked, payment_amount)
        flash('Assignment added', 'success')
    except Exception as e:
        flash(f'Error adding assignment: {e}', 'danger')
    return redirect(url_for('contractors'))

@app.route('/assignment/<int:assignment_id>/delete', methods=['POST'])
def delete_assignment(assignment_id):
    try:
        queries.delete_assignment(assignment_id)
        flash('Assignment deleted', 'success')
    except Exception as e:
        flash(f'Error deleting assignment: {e}', 'danger')
    return redirect(url_for('contractors'))

# ---------------- Run demo queries ----------------
@app.route('/run_queries')
def run_queries():
    results = {}
    try:
        res1 = query("SELECT Name FROM Heritage_Site WHERE Site_ID IN (SELECT Site_ID FROM Restoration_Project WHERE Status = 'Ongoing')", fetchall=True)
        res2 = query("SELECT fa.Project_ID, rp.Title, SUM(fa.Amount) AS Total_Funding FROM Funding_Allocation fa JOIN Restoration_Project rp ON fa.Project_ID = rp.Project_ID GROUP BY fa.Project_ID, rp.Title ORDER BY Total_Funding DESC", fetchall=True)
        res3 = query("SELECT rp.Project_ID, rp.Title, c.Name AS Contractor_Name, SUM(a.Payment_Amount) AS Total_Paid FROM Restoration_Project rp JOIN Activity act ON rp.Project_ID = act.Project_ID JOIN Assignment a ON a.Activity_ID = act.Activity_ID JOIN Contractor c ON a.Contractor_ID = c.Contractor_ID GROUP BY rp.Project_ID, rp.Title, c.Name ORDER BY rp.Project_ID, Total_Paid DESC", fetchall=True)
        res4 = query("SELECT Project_ID, COUNT(*) AS Activity_Count FROM Activity GROUP BY Project_ID HAVING COUNT(*) > 1", fetchall=True)
        results['ongoing_sites'] = res1
        results['funding_per_project'] = res2
        results['contractor_payments'] = res3
        results['projects_many_activities'] = res4
    except Exception as e:
        flash(f'Error running demo queries: {e}', 'danger')
    return render_template('index.html', query_results=results, projects=queries.get_projects(), sites=queries.get_sites())

if __name__ == '__main__':
    app.run(debug=True)
