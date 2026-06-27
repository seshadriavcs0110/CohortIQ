CREATE OR REPLACE VIEW vw_placement_summary AS

SELECT

branch,

COUNT(*) total_students,

SUM(

CASE

WHEN placement_status='Placed'

THEN 1

ELSE 0

END

) placed_students,

ROUND(

SUM(

CASE

WHEN placement_status='Placed'

THEN 1

ELSE 0

END

)*100.0/COUNT(*)

,2) placement_percentage,

ROUND(

AVG(TRY_CAST(package_lpa AS double))

,2) average_package,

MAX(package_lpa) highest_package

FROM student_lifecycle

GROUP BY branch;