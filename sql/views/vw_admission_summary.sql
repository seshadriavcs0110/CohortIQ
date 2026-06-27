CREATE OR REPLACE VIEW vw_admission_summary AS

SELECT

    admission_year,
    branch,

    COUNT(student_id) AS total_students,

    MAX(sanctioned_seats) AS sanctioned_seats,

    MAX(admitted_seats) AS admitted_seats,

    ROUND(
        MAX(admitted_seats) * 100.0 /
        MAX(sanctioned_seats),2
    ) AS seat_fill_rate,
    ROUND(
        AVG(TRY_CAST(twelfth_percentage AS DOUBLE)),2) AS  avg_xii_percentage,

    ROUND(AVG(entrance_cut_off),2) AS avg_cutoff,

    SUM(
        CASE
            WHEN first_generation='Yes' THEN 1
            ELSE 0
        END
    ) first_generation_students

FROM student_lifecycle

GROUP BY
admission_year,
branch;