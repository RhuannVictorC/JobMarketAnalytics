
USE job_market_db;

-- 1. Quantidade total de vagas
SELECT COUNT(*) AS total_jobs
FROM jobs;

-- 2. Quantidade de vagas por modelo de trabalho
SELECT work_model, COUNT(*) AS total
FROM jobs
GROUP BY work_model
ORDER BY total DESC;

-- 3. Quantidade de vagas por senioridade
SELECT seniority, COUNT(*) AS total
FROM jobs
GROUP BY seniority
ORDER BY total DESC;

-- 4. Quantidade de vagas por estado
SELECT location_region, COUNT(*) AS total
FROM jobs
GROUP BY location_region
ORDER BY total DESC;

-- 5. Empresas com mais vagas
SELECT company_name, COUNT(*) AS total
FROM jobs
GROUP BY company_name
ORDER BY total DESC
LIMIT 10;

-- 6. Quantidade de vagas com e sem salário informado
SELECT
    CASE
        WHEN salary_min IS NULL THEN 'Sem salário informado'
        ELSE 'Com salário informado'
    END AS salary_status,
    COUNT(*) AS total
FROM jobs
GROUP BY salary_status;
