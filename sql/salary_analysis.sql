
USE job_market_db;

-- 1. Quantidade de vagas com salário informado
SELECT
    COUNT(*) AS jobs_with_salary
FROM jobs
WHERE salary_min IS NOT NULL;

-- 2. Estatísticas salariais
SELECT
    salary_currency,
    salary_period,
    COUNT(*) AS total_jobs,
    ROUND(AVG(salary_min), 2) AS average_min_salary,
    ROUND(AVG(salary_max), 2) AS average_max_salary,
    MIN(salary_min) AS lowest_salary,
    MAX(salary_max) AS highest_salary
FROM jobs
WHERE salary_min IS NOT NULL
GROUP BY salary_currency, salary_period;

-- 3. Vagas com salário informado
SELECT
    title,
    company_name,
    location_city,
    salary_min,
    salary_max,
    salary_currency,
    salary_period
FROM jobs
WHERE salary_min IS NOT NULL
ORDER BY salary_min DESC;

-- 4. Distribuição de vagas por situação salarial
SELECT
    CASE
        WHEN salary_min IS NULL THEN 'Sem salario informado'
        ELSE 'Com salario informado'
    END AS salary_status,
    COUNT(*) AS total_jobs
FROM jobs
GROUP BY salary_status;
