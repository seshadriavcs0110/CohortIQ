CREATE OR REPLACE TABLE student_lifecycle AS

SELECT

    a.student_id,
    a.student_name,
    a.branch,
    a.batch,
    a.admission_year,
    a.sec as section,
    a.gender,
    a.community,
    a.district,
    a.state,
    a.admission_type,
    a.entrance_rank,
    a.entrance_cut_off,
    a.twelfth_percentage,
    a.tenth_percentage,
    a.first_generation,

    ac.year_of_study,
    ac.cgpa,
    ac.backlogs,
    ac.attendance,

    p.placement_status,
    p.company_name,
    --p.company_tier,
    --p.core_it,
    p.package_lpa,
    --p.internship_company,
    --p.internship_converted,
    --p.higher_studies,
    --p.entrepreneurship,
    p.placed_on as offer_date,

    b.sanctioned_seats,
    b.admitted_seats

FROM admissions a

LEFT JOIN academics ac
ON a.student_id = ac.student_id

LEFT JOIN placements p
ON a.student_id = p.student_id

LEFT JOIN BranchIntake b
on a.branch=b.branch and a.admission_year=b.admission_year;