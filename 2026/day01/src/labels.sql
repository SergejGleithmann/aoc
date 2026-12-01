DROP TABLE IF EXISTS things;
CREATE TABLE things (label INT);
.mode csv
.import 2026/day01/resources/input.txt things

-- PART 01
SELECT CAST(ROUND(POW(2, SUM(LOG(2, label)))) AS INTEGER) FROM (
    SELECT label, COUNT(*) AS cnt 
    FROM things 
    GROUP BY label 
    ORDER BY cnt DESC 
    LIMIT 3 
);

-- Part 02
SELECT CAST(ROUND(POW(2, SUM(LOG(2, label)))) AS INTEGER) FROM (
    SELECT label, COUNT(*) AS cnt 
    FROM things 
    GROUP BY label 
    ORDER BY cnt ASC 
    LIMIT 3 
);

-- POOR MANS MULT:
--SELECT LOG(2, POW(2, 4)) FROM things limit 1;