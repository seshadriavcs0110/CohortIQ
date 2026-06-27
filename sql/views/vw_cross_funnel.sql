CREATE OR REPLACE VIEW vw_cross_funnel AS

SELECT

branch,

COUNT(*) admitted,

SUM(

CASE

WHEN cgpa IS NOT NULL

THEN 1

ELSE 0

END

) academically_active,

SUM(

CASE

WHEN placement_status='Placed'

THEN 1

ELSE 0

END

) placed

FROM student_lifecycle

GROUP BY branch;