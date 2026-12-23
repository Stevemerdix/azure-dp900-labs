"""
Lab 05: generate SYNTHETIC patient data and load it into labdb (clinical schema).
No real patient information is used anywhere in this script.

Setup (Windows):
  1. Install Python 3.10+ from python.org
  2. Install the ODBC driver: "ODBC Driver 18 for SQL Server" (search Microsoft's site)
  3. In Command Prompt:  pip install pyodbc
  4. Run:                python 05_generate_data.py
"""
import random
import datetime as dt
import getpass
import pyodbc

SERVER = "stevemerdix.database.windows.net"
DATABASE = "labdb"
USER = "stevemerdix"

random.seed(42)  # same dataset every run, so results are reproducible

START = dt.date(2024, 1, 1)
END = dt.date(2026, 11, 30)  # no admissions after this date
N_PATIENTS = 5000

FACILITIES = [
    (1, "Central Hospital", "Hospital"),
    (2, "Riverside Hospital", "Hospital"),
    (3, "North Clinic", "Clinic"),
    (4, "Westside Clinic", "Clinic"),
]
FACILITY_WEIGHTS = [35, 30, 20, 15]

# department -> list of (ICD-10 code, description, severity 1-3, length-of-stay range in days)
DEPARTMENTS = {
    "Cardiology": [
        ("I50.9", "Heart failure, unspecified", 3, (3, 10)),
        ("I10", "Essential hypertension", 1, (1, 3)),
    ],
    "Respiratory": [
        ("J44.9", "COPD, unspecified", 2, (2, 7)),
        ("J18.9", "Pneumonia, unspecified", 3, (3, 9)),
    ],
    "Orthopaedics": [
        ("S72.9", "Femur fracture, unspecified", 3, (4, 12)),
    ],
    "General Medicine": [
        ("E11.9", "Type 2 diabetes without complications", 2, (1, 5)),
        ("N39.0", "Urinary tract infection, site not specified", 2, (1, 4)),
    ],
    "Maternity": [
        ("O80", "Single spontaneous delivery", 1, (2, 4)),
    ],
}
POSTCODE_AREAS = ["NJ08", "NJ07", "NJ02", "NY10", "PA19"]


def random_date(start, end):
    return start + dt.timedelta(days=random.randint(0, (end - start).days))


# ---- build the synthetic data ----------------------------------------------
patients = []
for pid in range(1, N_PATIENTS + 1):
    patients.append((
        pid,
        random.choice("MF"),
        random.randint(1930, 2010),
        random.choice(POSTCODE_AREAS),
    ))

encounters = []   # (EncounterID, PatientID, FacilityID, AdmitDate, DischargeDate, Department)
diagnoses = []    # (EncounterID, ICD10Code, Description, Severity)
enc_id = 0

for pid, *_ in patients:
    admit = random_date(START, END)
    n_admissions = random.choices([1, 2, 3], weights=[70, 20, 10])[0]
    for _ in range(n_admissions):
        dept = random.choice(list(DEPARTMENTS))
        code, desc, severity, (lo, hi) = random.choice(DEPARTMENTS[dept])
        discharge = admit + dt.timedelta(days=random.randint(lo, hi))
        if discharge > END:
            break
        facility = random.choices([f[0] for f in FACILITIES], weights=FACILITY_WEIGHTS)[0]
        enc_id += 1
        encounters.append((enc_id, pid, facility, admit, discharge, dept))
        diagnoses.append((enc_id, code, desc, severity))
        # 25% of the time the next admission is a 30-day readmission; otherwise 2-12 months later
        gap = random.randint(1, 30) if random.random() < 0.25 else random.randint(60, 365)
        admit = discharge + dt.timedelta(days=gap)
        if admit > END:
            break

print(f"Generated: {len(patients)} patients, {len(encounters)} encounters, {len(diagnoses)} diagnoses")

# ---- load into Azure SQL -----------------------------------------------------
pwd = getpass.getpass("SQL admin password (typing is hidden): ")
conn_str = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={SERVER};DATABASE={DATABASE};UID={USER};PWD={pwd};"
    "Encrypt=yes;TrustServerCertificate=no;"
)

conn = pyodbc.connect(conn_str)
cur = conn.cursor()
cur.fast_executemany = True

# clear old data so the script can be re-run safely (child tables first)
cur.execute("DELETE FROM clinical.Diagnoses;")
cur.execute("DELETE FROM clinical.Encounters;")
cur.execute("DELETE FROM clinical.Patients;")
cur.execute("DELETE FROM clinical.Facilities;")

cur.executemany("INSERT INTO clinical.Facilities (FacilityID, Name, FacilityType) VALUES (?,?,?)", FACILITIES)
cur.executemany("INSERT INTO clinical.Patients (PatientID, Sex, BirthYear, PostcodeArea) VALUES (?,?,?,?)", patients)
cur.executemany(
    "INSERT INTO clinical.Encounters (EncounterID, PatientID, FacilityID, AdmitDate, DischargeDate, Department) "
    "VALUES (?,?,?,?,?,?)", encounters)
cur.executemany(
    "INSERT INTO clinical.Diagnoses (EncounterID, ICD10Code, Description, Severity) VALUES (?,?,?,?)", diagnoses)

conn.commit()
cur.close()
conn.close()
print("Loaded into labdb.clinical. Done.")
