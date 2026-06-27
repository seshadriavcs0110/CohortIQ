CREATE OR REPLACE VIEW vw_at_risk_students AS

SELECT

student_id,

student_name,

branch,

cgpa,

attendance,

backlogs,

CASE

WHEN cgpa<6.5
THEN 'Low CGPA'

WHEN attendance<75
THEN 'Low Attendance'

WHEN backlogs>2
THEN 'High Backlogs'

ELSE 'Healthy'

END

AS risk_reason

FROM student_lifecycle

WHERE

cgpa<6.5

OR attendance<75

OR backlogs>2;