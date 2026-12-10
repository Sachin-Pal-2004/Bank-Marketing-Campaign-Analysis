/*
Project : Predicting Bank Marketing Campaign Success Using Machine Learning
Database: MySQL
Purpose : Database setup, data validation, and exploratory subscription analysis.

Import note:
- Import the CSV into bank_marketing_staging because it contains the 21 source
  columns and does not require the auto-increment id column.
- bank_marketing is the main table structure with an additional auto-increment id.
*/

/* ============================================================================
   1. DATABASE SETUP
   ============================================================================ */

CREATE DATABASE mca_bank_marketing;
USE mca_bank_marketing;


/* ============================================================================
   2. TABLE CREATION
   ============================================================================ */

-- Main table structure (includes an auto-increment primary key).
CREATE TABLE bank_marketing (
    id INT AUTO_INCREMENT PRIMARY KEY,
    age INT,
    job VARCHAR(50),
    marital VARCHAR(30),
    education VARCHAR(50),
    `default` VARCHAR(10),
    housing VARCHAR(10),
    loan VARCHAR(10),
    contact VARCHAR(30),
    month VARCHAR(10),
    day_of_week VARCHAR(15),
    duration INT,
    campaign INT,
    pdays INT,
    previous INT,
    poutcome VARCHAR(30),
    emp_var_rate DECIMAL(6,3),
    cons_price_idx DECIMAL(8,3),
    cons_conf_idx DECIMAL(8,3),
    euribor3m DECIMAL(8,3),
    nr_employed DECIMAL(10,1),
    y VARCHAR(5)
);

-- Staging table: matches the 21 columns in the source CSV for import.
CREATE TABLE bank_marketing_staging (
    age INT,
    job VARCHAR(50),
    marital VARCHAR(30),
    education VARCHAR(50),
    `default` VARCHAR(10),
    housing VARCHAR(10),
    loan VARCHAR(10),
    contact VARCHAR(30),
    month VARCHAR(10),
    day_of_week VARCHAR(15),
    duration INT,
    campaign INT,
    pdays INT,
    previous INT,
    poutcome VARCHAR(30),
    emp_var_rate DECIMAL(6,3),
    cons_price_idx DECIMAL(8,3),
    cons_conf_idx DECIMAL(8,3),
    euribor3m DECIMAL(8,3),
    nr_employed DECIMAL(10,1),
    y VARCHAR(5)
);


/* ============================================================================
   3. DATA VALIDATION AND INITIAL INSPECTION
   ============================================================================ */

-- 3.1 Total number of imported records.
SELECT COUNT(*) AS total_records
FROM bank_marketing_staging;

-- 3.2 Preview the first 10 records.
SELECT *
FROM bank_marketing_staging
LIMIT 10;

-- 3.3 Inspect table columns and data types.
DESCRIBE bank_marketing_staging;

-- 3.4 Check subscription class distribution.
SELECT
    y,
    COUNT(*) AS total_customers
FROM bank_marketing_staging
GROUP BY y;

-- 3.5 Check for duplicate groups across all 21 source columns.
SELECT COUNT(*) AS duplicate_groups
FROM (
    SELECT
        age, job, marital, education, `default`,
        housing, loan, contact, month, day_of_week,
        duration, campaign, pdays, previous, poutcome,
        emp_var_rate, cons_price_idx, cons_conf_idx,
        euribor3m, nr_employed, y,
        COUNT(*) AS occurrences
    FROM bank_marketing_staging
    GROUP BY
        age, job, marital, education, `default`,
        housing, loan, contact, month, day_of_week,
        duration, campaign, pdays, previous, poutcome,
        emp_var_rate, cons_price_idx, cons_conf_idx,
        euribor3m, nr_employed, y
    HAVING COUNT(*) > 1
) AS duplicate_records;

-- 3.6 Check NULL values in selected columns.
SELECT
    SUM(age IS NULL) AS missing_age,
    SUM(job IS NULL) AS missing_job,
    SUM(education IS NULL) AS missing_education,
    SUM(y IS NULL) AS missing_subscription
FROM bank_marketing_staging;

-- 3.7 Check the MySQL account currently connected.
SELECT CURRENT_USER();


/* ============================================================================
   4. OVERALL BUSINESS / CAMPAIGN KPIs
   ============================================================================ */

SELECT
    COUNT(*) AS total_customers,
    SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) AS subscribed_customers,
    SUM(CASE WHEN y = 'no' THEN 1 ELSE 0 END) AS not_subscribed_customers,
    ROUND(
        SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS overall_subscription_rate,
    ROUND(AVG(age), 2) AS average_customer_age,
    ROUND(AVG(duration), 2) AS average_call_duration,
    ROUND(AVG(campaign), 2) AS average_campaign_contacts
FROM bank_marketing_staging;


/* ============================================================================
   5. CUSTOMER PROFILE ANALYSIS
   ============================================================================ */

-- 5.1 Subscription analysis by job category.
SELECT
    job,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) AS subscribed_customers,
    ROUND(
        SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS subscription_rate
FROM bank_marketing_staging
GROUP BY job
ORDER BY subscription_rate DESC;

-- 5.2 Subscription analysis by education level.
SELECT
    education,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) AS subscribed_customers,
    ROUND(
        SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS subscription_rate
FROM bank_marketing_staging
GROUP BY education
ORDER BY subscription_rate DESC;

-- 5.3 Subscription analysis by marital status.
SELECT
    marital,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) AS subscribed_customers,
    ROUND(
        SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS subscription_rate
FROM bank_marketing_staging
GROUP BY marital
ORDER BY subscription_rate DESC;

-- 5.4 Subscription analysis by age group.
SELECT
    CASE
        WHEN age < 25 THEN 'Below 25'
        WHEN age BETWEEN 25 AND 34 THEN '25-34'
        WHEN age BETWEEN 35 AND 44 THEN '35-44'
        WHEN age BETWEEN 45 AND 54 THEN '45-54'
        WHEN age BETWEEN 55 AND 64 THEN '55-64'
        ELSE '65+'
    END AS age_group,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) AS subscribed_customers,
    ROUND(
        SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS subscription_rate
FROM bank_marketing_staging
GROUP BY age_group
ORDER BY subscription_rate DESC;

-- 5.5 Subscription analysis by housing and personal loan status.
SELECT
    housing,
    loan,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) AS subscribed_customers,
    ROUND(
        SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS subscription_rate
FROM bank_marketing_staging
GROUP BY housing, loan
ORDER BY subscription_rate DESC;


/* ============================================================================
   6. CONTACT CHANNEL AND CAMPAIGN FREQUENCY ANALYSIS
   ============================================================================ */

-- 6.1 Subscription analysis by contact method.
SELECT
    contact,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) AS subscribed_customers,
    ROUND(
        SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS subscription_rate
FROM bank_marketing_staging
GROUP BY contact
ORDER BY subscription_rate DESC;

-- 6.2 Subscription rate by exact number of contacts in the current campaign.
SELECT
    CASE
        WHEN campaign = 1 THEN '1 Contact'
        WHEN campaign = 2 THEN '2 Contacts'
        WHEN campaign = 3 THEN '3 Contacts'
        WHEN campaign = 4 THEN '4 Contacts'
        WHEN campaign = 5 THEN '5 Contacts'
        ELSE '6+ Contacts'
    END AS campaign_group,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) AS subscribed_customers,
    ROUND(
        SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS subscription_rate
FROM bank_marketing_staging
GROUP BY campaign_group
ORDER BY
    CASE campaign_group
        WHEN '1 Contact' THEN 1
        WHEN '2 Contacts' THEN 2
        WHEN '3 Contacts' THEN 3
        WHEN '4 Contacts' THEN 4
        WHEN '5 Contacts' THEN 5
        ELSE 6
    END;

-- 6.3 Subscription rate by grouped campaign-contact frequency.
SELECT
    CASE
        WHEN campaign = 1 THEN '1 Contact'
        WHEN campaign BETWEEN 2 AND 3 THEN '2-3 Contacts'
        WHEN campaign BETWEEN 4 AND 5 THEN '4-5 Contacts'
        ELSE '6+ Contacts'
    END AS campaign_frequency,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) AS subscribed_customers,
    ROUND(
        SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS subscription_rate
FROM bank_marketing_staging
GROUP BY campaign_frequency
ORDER BY subscription_rate DESC;


/* ============================================================================
   7. PREVIOUS CAMPAIGN / CONTACT HISTORY ANALYSIS
   ============================================================================ */

-- 7.1 Subscription rate by outcome of the previous campaign.
SELECT
    poutcome,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) AS subscribed_customers,
    ROUND(
        SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS subscription_rate
FROM bank_marketing_staging
GROUP BY poutcome
ORDER BY subscription_rate DESC;

-- 7.2 Subscription rate by previous contact history.
-- In this dataset, pdays = 999 represents no previous contact.
SELECT
    CASE
        WHEN pdays = 999 THEN 'Never Contacted'
        ELSE 'Previously Contacted'
    END AS contact_history,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) AS subscribed_customers,
    ROUND(
        SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS subscription_rate
FROM bank_marketing_staging
GROUP BY contact_history
ORDER BY subscription_rate DESC;


/* ============================================================================
   8. CAMPAIGN TIMING ANALYSIS
   ============================================================================ */

-- 8.1 Subscription rate by month.
SELECT
    month,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) AS subscribed_customers,
    ROUND(
        SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS subscription_rate
FROM bank_marketing_staging
GROUP BY month
ORDER BY FIELD(
    month,
    'jan', 'feb', 'mar', 'apr', 'may', 'jun',
    'jul', 'aug', 'sep', 'oct', 'nov', 'dec'
);

-- 8.2 Total customer records by month (volume only).
SELECT
    month,
    COUNT(*) AS total_customers
FROM bank_marketing_staging
GROUP BY month
ORDER BY FIELD(
    month,
    'jan', 'feb', 'mar', 'apr', 'may', 'jun',
    'jul', 'aug', 'sep', 'oct', 'nov', 'dec'
);

-- 8.3 Subscription rate by day of the week.
SELECT
    day_of_week,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) AS subscribed_customers,
    ROUND(
        SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS subscription_rate
FROM bank_marketing_staging
GROUP BY day_of_week
ORDER BY subscription_rate DESC;


/* ============================================================================
   9. CALL DURATION ANALYSIS
   ============================================================================ */

-- 9.1 Subscription rate by call-duration category.
-- Duration is known only after a call; treat this as retrospective analysis,
-- not as a feature available before deciding whom to contact.
SELECT
    CASE
        WHEN duration < 100 THEN 'Short Call'
        WHEN duration BETWEEN 100 AND 300 THEN 'Medium Call'
        ELSE 'Long Call'
    END AS call_category,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) AS subscribed_customers,
    ROUND(
        SUM(CASE WHEN y = 'yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*),
        2
    ) AS subscription_rate
FROM bank_marketing_staging
GROUP BY call_category
ORDER BY subscription_rate DESC;

-- 9.2 Average, minimum, and maximum call duration by subscription status.
SELECT
    y AS subscription_status,
    COUNT(*) AS total_customers,
    ROUND(AVG(duration), 2) AS avg_call_duration,
    MIN(duration) AS min_duration,
    MAX(duration) AS max_duration
FROM bank_marketing_staging
GROUP BY y;
