-- 1527. Patients With a Condition
-- Difficulty: Easy
-- https://leetcode.com/problems/patients-with-a-condition/
-- Runtime: 389 ms | Memory: 0B

# Write your MySQL query statement below
SELECT patient_id, patient_name, conditions
FROM Patients
WHERE conditions LIKE 'DIAB1%' OR conditions LIKE '% DIAB1%';
