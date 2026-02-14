CREATE OR REPLACE VIEW employee_attrition_clean_v AS
SELECT *,
  CASE WHEN OverTime='Yes' AND JobSatisfaction IN (1,2) THEN 1 ELSE 0 END
    AS flag_overtime_low_satisfaction,
  CASE WHEN YearsSinceLastPromotion >= 3 AND JobSatisfaction IN (1,2) THEN 1 ELSE 0 END
    AS flag_stagnation
FROM employee_attrition_raw;

SELECT
  COUNT(*) AS total_employees,
  SUM(Attrition='Yes') AS total_attritions,
  ROUND(100 * AVG(Attrition='Yes'),2) AS attrition_rate_pct
FROM employee_attrition_clean_v;

SELECT Department,
       ROUND(100*AVG(Attrition='Yes'),2) AS attrition_pct
FROM employee_attrition_clean_v
GROUP BY Department;

SELECT JobRole,
       ROUND(100*AVG(Attrition='Yes'),2) AS attrition_pct
FROM employee_attrition_clean_v
GROUP BY JobRole;