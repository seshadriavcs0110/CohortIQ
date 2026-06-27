CREATE OR REPLACE VIEW vw_company_summary AS

SELECT

company_name,

--company_tier,

--core_it,

COUNT(*) total_offers,

ROUND(AVG(TRY_CAST(package_lpa AS DOUBLE)),2) average_package

FROM student_lifecycle

WHERE placement_status='Placed'

GROUP BY

company_name;