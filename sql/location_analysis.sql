
USE job_market_db;

-- 1. Quantidade de vagas por estado
SELECT
    location_region AS state,
    COUNT(*) AS total_jobs
FROM jobs
GROUP BY location_region
ORDER BY total_jobs DESC;

-- 2. Quantidade de vagas por cidade
SELECT
    location_city AS city,
    location_region AS state,
    COUNT(*) AS total_jobs
FROM jobs
GROUP BY location_city, location_region
ORDER BY total_jobs DESC;

-- 3. Distribuição percentual por estado
SELECT
    location_region AS state,
    COUNT(*) AS total_jobs,
    ROUND(
        COUNT(*) * 100.0 / (SELECT COUNT(*) FROM jobs),
        2
    ) AS percentage
FROM jobs
GROUP BY location_region
ORDER BY total_jobs DESC;

-- 4. Estados com maior quantidade de empresas
SELECT
    location_region AS state,
    COUNT(DISTINCT company_id) AS total_companies
FROM jobs
GROUP BY location_region
ORDER BY total_companies DESC;
