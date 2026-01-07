--------------------------------------------------------------
-- 1. FUNCTION: PROJECT COMPLETION %
--------------------------------------------------------------
CREATE OR REPLACE FUNCTION get_project_completion(p_project_id INT)
RETURNS NUMERIC AS $$
DECLARE
    total_activities INT;
    completed_activities INT;
BEGIN
    SELECT COUNT(*) INTO total_activities
    FROM Activity
    WHERE Project_ID = p_project_id;

    IF total_activities = 0 THEN
        RETURN 0;
    END IF;

    SELECT COUNT(*) INTO completed_activities
    FROM Activity
    WHERE Project_ID = p_project_id
      AND Progress_Status = 'Completed';

    RETURN (completed_activities * 100.0 / total_activities);
END;
$$ LANGUAGE plpgsql;


--------------------------------------------------------------
-- 2. PROCEDURE: ADD FUNDING (WITH AUTO BUDGET UPDATE)
--------------------------------------------------------------
CREATE OR REPLACE PROCEDURE add_funding(
    p_project_id INT,
    p_source_id INT,
    p_amount NUMERIC,
    p_purpose TEXT
)
LANGUAGE plpgsql
AS $$
BEGIN
    -- Insert funding allocation
    INSERT INTO Funding_Allocation (Project_ID, Source_ID, Amount, Purpose, Allocated_Date)
    VALUES (p_project_id, p_source_id, p_amount, p_purpose, CURRENT_DATE);

    -- Update project's total budget
    UPDATE Restoration_Project
    SET Total_Budget = COALESCE(Total_Budget, 0) + p_amount
    WHERE Project_ID = p_project_id;
END;
$$;


--------------------------------------------------------------
-- 3. TRIGGER: AUTO UPDATE PROJECT BUDGET AFTER FUNDING INSERT
--------------------------------------------------------------
CREATE OR REPLACE FUNCTION trg_update_budget_after_funding()
RETURNS TRIGGER AS $$
BEGIN
    UPDATE Restoration_Project
    SET Total_Budget = COALESCE(Total_Budget, 0) + NEW.Amount
    WHERE Project_ID = NEW.Project_ID;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS update_project_budget ON Funding_Allocation;
CREATE TRIGGER update_project_budget
AFTER INSERT ON Funding_Allocation
FOR EACH ROW
EXECUTE FUNCTION trg_update_budget_after_funding();


--------------------------------------------------------------
-- 4. TRIGGER: REDUCE BUDGET WHEN FUNDING IS DELETED
--------------------------------------------------------------
CREATE OR REPLACE FUNCTION trg_reduce_budget_on_delete()
RETURNS TRIGGER AS $$
BEGIN
    UPDATE Restoration_Project
    SET Total_Budget = COALESCE(Total_Budget, 0) - OLD.Amount
    WHERE Project_ID = OLD.Project_ID;

    RETURN OLD;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS reduce_budget_trigger ON Funding_Allocation;
CREATE TRIGGER reduce_budget_trigger
AFTER DELETE ON Funding_Allocation
FOR EACH ROW
EXECUTE FUNCTION trg_reduce_budget_on_delete();


--------------------------------------------------------------
-- 5. PROCEDURE: VALIDATE ACTIVITY COSTS
-- Prevent Actual_Cost > Estimated_Cost
--------------------------------------------------------------
CREATE OR REPLACE PROCEDURE validate_activity_costs()
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE Activity
    SET Actual_Cost = Estimated_Cost
    WHERE Actual_Cost > Estimated_Cost;
END;
$$;


--------------------------------------------------------------
-- 6. TRIGGER: ENFORCE COST VALIDATION ON ACTIVITY UPDATE
--------------------------------------------------------------
CREATE OR REPLACE FUNCTION trg_activity_cost_validation()
RETURNS TRIGGER AS $$
BEGIN
    IF NEW.Actual_Cost > NEW.Estimated_Cost THEN
        RAISE WARNING 'Actual cost cannot exceed estimated cost. Adjusting.';
        NEW.Actual_Cost = NEW.Estimated_Cost;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS validate_cost_trigger ON Activity;
CREATE TRIGGER validate_cost_trigger
BEFORE INSERT OR UPDATE ON Activity
FOR EACH ROW
EXECUTE FUNCTION trg_activity_cost_validation();


--------------------------------------------------------------
-- 7. UTILITY FUNCTION: TOTAL PAYMENTS MADE TO A CONTRACTOR
--------------------------------------------------------------
CREATE OR REPLACE FUNCTION total_contractor_payments(p_contractor_id INT)
RETURNS NUMERIC AS $$
DECLARE
    total_payment NUMERIC;
BEGIN
    SELECT SUM(Payment_Amount)
    INTO total_payment
    FROM Assignment
    WHERE Contractor_ID = p_contractor_id;

    RETURN COALESCE(total_payment, 0);
END;
$$ LANGUAGE plpgsql;


--------------------------------------------------------------
-- 8. TRIGGER: AUTO-LOG ACTIVITY COMPLETION DATE
--------------------------------------------------------------
CREATE OR REPLACE FUNCTION trg_set_completion_date()
RETURNS TRIGGER AS $$
BEGIN
    IF NEW.Progress_Status = 'Completed' AND NEW.End_Date IS NULL THEN
        NEW.End_Date = CURRENT_DATE;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS activity_completion_date_trigger ON Activity;
CREATE TRIGGER activity_completion_date_trigger
BEFORE UPDATE ON Activity
FOR EACH ROW
EXECUTE FUNCTION trg_set_completion_date();

--------------------------------------------------------------
-- ALL PROCEDURES, FUNCTIONS, TRIGGERS CREATED SUCCESSFULLY
--------------------------------------------------------------
