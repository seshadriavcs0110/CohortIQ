CREATE OR REPLACE VIEW vw_management_recommendations AS

SELECT

branch,

avg_cgpa,

avg_attendance,

placement_percentage,

avg_backlogs,

avg_package,

CASE

WHEN

placement_percentage >= 90
AND avg_cgpa >= 8
AND avg_backlogs < 1

THEN 'High Performing'

WHEN

avg_cgpa >= 8
AND placement_percentage < 75

THEN 'Strong Academics, Weak Placement'

WHEN

placement_percentage >= 90
AND avg_cgpa < 7

THEN 'Placement Strong, Academic Improvement Needed'

WHEN

avg_backlogs > 2

THEN 'High Backlog Risk'

WHEN

avg_attendance < 75

THEN 'Attendance Intervention Required'

ELSE

'Needs Monitoring'

END

AS category,

CASE

WHEN

placement_percentage >= 90
AND avg_cgpa >= 8

THEN
'Maintain current strategy. Increase Tier-1 recruiter engagement.'

WHEN

avg_cgpa >= 8
AND placement_percentage < 75

THEN
'Students perform well academically but placement conversion is low. Strengthen placement training, mock interviews and industry partnerships.'

WHEN

avg_backlogs > 2

THEN
'Reduce backlog count through remedial coaching and continuous assessment.'

WHEN

avg_attendance < 75

THEN
'Improve attendance through mentoring, counselling and parent engagement.'

WHEN

placement_percentage < 60

THEN
'Immediate placement intervention required. Increase company outreach and skill development.'

ELSE

'Continue monitoring academic and placement performance.'

END

AS recommendation

FROM vw_branch_performance;