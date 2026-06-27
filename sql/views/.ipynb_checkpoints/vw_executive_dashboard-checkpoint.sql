CREATE OR REPLACE VIEW vw_executive_dashboard AS

SELECT

branch,

COUNT(*) students,

ROUND(AVG(cgpa),2) average_cgpa,

ROUND(AVG(attendance),2) average_attendance,

ROUND(AVG(TRY_CAST(package_lpa AS DOUBLE)),2) average_package,

ROUND(

SUM(

CASE

WHEN placement_status='Placed'

THEN 1

ELSE 0

END

)*100.0/

COUNT(*)

,2) placement_percentage,

ROUND(AVG(TRY_CAST(twelfth_percentage as DOUBLE)),2) average_xii_percentage

FROM student_lifecycle

GROUP BY branch;