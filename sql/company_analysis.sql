USE job_market_db;

-- 1. Quantidade de vagas por empresa
SELECT
    company_name,
    COUNT(*) AS total_jobs
FROM jobs
GROUP BY company_name
ORDER BY total_jobs DESC, company_name;

-- 2. Empresas e quantidade de vagas por estado
SELECT
    location_region AS state,
    company_name,
    COUNT(*) AS total_jobs
FROM jobs
GROUP BY location_region, company_name
ORDER BY state, total_jobs DESC;

-- 3. Empresas com mais de uma vaga cadastrada
SELECT
    company_name,
    COUNT(*) AS total_jobs
FROM jobs
GROUP BY company_name
HAVING COUNT(*) > 1
ORDER BY total_jobs DESC;