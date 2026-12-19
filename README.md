# SWYNEX Day 4 – Recovery Procedure

## Project Overview

This project is developed as part of the SWYNEX Cloud Computing Internship Day 4 assignment. It demonstrates backup, rollback and recovery procedures in a simulated cloud deployment environment.

## Objectives

- Create and maintain data backups.
- Restore data after incorrect modifications.
- Recover accidentally deleted files.
- Verify data integrity using SHA-256 checksums.
- Perform validation testing.
- Document recovery procedures in a recovery runbook.

## Tools and Technologies

- Python
- Windows PowerShell
- Visual Studio Code
- CSV and JSON
- SHA-256
- Git and GitHub

## Project Structure

| Directory   | Description                            |
| ----------- | -------------------------------------- |
| input       | Original synthetic input files         |
| working     | Working dataset and test files         |
| backup      | Backup dataset                         |
| output      | Recovery runbook and recovered dataset |
| scripts     | Python validation script               |
| validation  | Expected and observed test results     |
| screenshots | Execution and validation evidence      |

## Implementation

1. Create a working copy of the original dataset.
2. Create a backup of the working dataset.
3. Verify backup integrity using SHA-256.
4. Simulate an incorrect data modification.
5. Perform rollback using the backup.
6. Simulate accidental file deletion.
7. Recover the deleted file.
8. Verify recovered data integrity.
9. Execute validation tests.
10. Document the recovery procedure.

## Validation Tests

| Test ID | Test Case            | Expected Result         |
| ------- | -------------------- | ----------------------- |
| T01     | Normal input         | Accept 24 valid records |
| T02     | Missing input        | Reject missing file     |
| T03     | Constraint violation | Reject negative value   |

Actual observed results and pass/fail status are available in `validation/validation-template.csv`.

## How to Run

Install Python 3 and open the project folder in Windows PowerShell or Visual Studio Code.

Follow the backup, rollback and recovery commands documented in `output/recovery-runbook.md`.

Execute the validation script:

```powershell
python scripts/validate.py
```

Review the terminal output and compare it with the expected validation results.

## Deliverables

- Recovery runbook
- Original synthetic dataset
- Backup dataset
- Recovered dataset
- Python validation script
- Validation report
- Screenshot evidence

## Assumptions

- All supplied data is synthetic.
- All operations are performed locally.
- Numerical input values must be non-negative.
- Backup files must be available and undamaged.

## Limitations

- No live cloud infrastructure is used.
- Backup and recovery operations are manual.
- Automated backup scheduling is not implemented.
- Local backups do not protect against complete disk failure.

## Conclusion

This project demonstrates backup, rollback, recovery and data integrity verification in a simulated cloud environment. It provides a documented and reproducible recovery workflow supported by validation tests and execution evidence.

## Author

akshada vinod pawar

B.Tech Information Technology

SWYNEX Cloud Computing Internship – Day 4
