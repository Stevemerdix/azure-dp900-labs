-- Lab 05: synthetic healthcare schema for labdb
-- Run in the Azure portal Query editor. No real patient data.

EXEC('CREATE SCHEMA clinical');

CREATE TABLE clinical.Facilities (
    FacilityID   INT PRIMARY KEY,
    Name         NVARCHAR(100) NOT NULL,
    FacilityType NVARCHAR(20)  NOT NULL
);

CREATE TABLE clinical.Patients (
    PatientID    INT PRIMARY KEY,
    Sex          CHAR(1)       NOT NULL,
    BirthYear    SMALLINT      NOT NULL,
    PostcodeArea NVARCHAR(10)  NOT NULL
);

CREATE TABLE clinical.Encounters (
    EncounterID   INT PRIMARY KEY,
    PatientID     INT NOT NULL REFERENCES clinical.Patients(PatientID),
    FacilityID    INT NOT NULL REFERENCES clinical.Facilities(FacilityID),
    AdmitDate     DATE NOT NULL,
    DischargeDate DATE NOT NULL,
    Department    NVARCHAR(50) NOT NULL,
    CONSTRAINT CK_Encounter_Dates CHECK (DischargeDate >= AdmitDate)
);

CREATE TABLE clinical.Diagnoses (
    DiagnosisID INT IDENTITY(1,1) PRIMARY KEY,
    EncounterID INT NOT NULL REFERENCES clinical.Encounters(EncounterID),
    ICD10Code   NVARCHAR(10)  NOT NULL,
    Description NVARCHAR(200) NOT NULL,
    Severity    TINYINT       NOT NULL
);
