CREATE OR REPLACE VIEW vw_executive_risk AS

SELECT

branch,

category,

recommendation,

placement_percentage,

avg_cgpa,

avg_attendance,

avg_backlogs,

avg_package

FROM vw_management_recommendations

ORDER BY

CASE

category

WHEN 'High Performing' THEN 1

WHEN 'Strong Academics, Weak Placement' THEN 2

WHEN 'Placement Strong, Academic Improvement Needed' THEN 3

WHEN 'Attendance Intervention Required' THEN 4

WHEN 'High Backlog Risk' THEN 5

ELSE 6

END;