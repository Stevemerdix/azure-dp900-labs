INSERT INTO dbo.Patients (PatientID, FullName, Age, Condition)
VALUES (1, 'Test Patient A', 45, 'Hypertension'),
       (2, 'Test Patient B', 32, 'Asthma'),
       (3, 'Test Patient C', 60, 'Diabetes');

SELECT * FROM dbo.Patients;