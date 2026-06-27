CREATE OR REPLACE VIEW vw_academic_summary AS

SELECT

branch,

COUNT(*) total_students,

ROUND(AVG(cgpa),2) average_cgpa,

ROUND(AVG(attendance),2) average_attendance,

ROUND(AVG(backlogs),2) average_backlogs,

MAX(cgpa) highest_cgpa,

MIN(cgpa) lowest_cgpa

FROM student_lifecycle

GROUP BY branch;