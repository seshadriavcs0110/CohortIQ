CREATE OR REPLACE VIEW vw_branch_performance AS


SELECT

    branch,

    COUNT(*) total_students,

    ROUND(AVG(cgpa),2) avg_cgpa,

    ROUND(AVG(attendance),2) avg_attendance,

    ROUND(AVG(TRY_CAST(package_lpa AS DOUBLE)),2) avg_package,

    ROUND(
        SUM(
            CASE
                WHEN placement_status='Placed'
                THEN 1
                ELSE 0
            END
        )*100.0/COUNT(*)
    ,2) placement_percentage,

    ROUND(AVG(backlogs),2) avg_backlogs,

    ROUND(
        AVG(TRY_CAST(twelfth_percentage AS DOUBLE)),2) AS  avg_xii

FROM student_lifecycle

GROUP BY branch;