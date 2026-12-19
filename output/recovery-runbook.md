# Recovery Runbook

**Project:** Simulated Demo Web Deployment  
**Organization:** SWYNEX Cloud Computing Internship  
**Task:** Day 4 – Document Recovery Procedure  
**Prepared by:** Siddhi Devanand Ghadge

## 1. Objective

The objective of this project is to demonstrate backup, rollback and recovery procedures to ensure data availability, integrity and reliability in a simulated cloud deployment environment.

## 2. Tools and Technologies

- Windows PowerShell
- Python
- Visual Studio Code
- CSV and JSON files
- SHA-256 checksum verification
- Git and GitHub for version control

## 3. Input Data

The project uses synthetic practice data containing 24 records and five fields:

- component
- environment
- requests
- storage_gb
- unit_cost

The original dataset is preserved in the input directory.

## 4. Backup Procedure

1. Identify the original input file.
2. Create a separate working copy.
3. Copy the working file into the backup directory.
4. Generate SHA-256 checksums.
5. Compare the original, working and backup file checksums.

Commands:

```
Copy-Item input\practice-data.csv working\practice-data.csv

Copy-Item working\practice-data.csv backup\practice-data-backup.csv

Get-FileHash input\practice-data.csv, working\practice-data.csv, backup\practice-data-backup.csv
```

Success criteria: All three checksum values must match.

Evidence: screenshots/01-backup-verification.png

## 5. Rollback Procedure

Rollback is performed when an incorrect modification affects the working dataset.

1. Simulate an incorrect modification.
2. Identify the invalid record.
3. Restore the working file from the backup.
4. Verify that the invalid record is removed.
5. Compare the restored file checksum with the original.

Commands:

```
Add-Content working\practice-data.csv "INVALID,local,-100,-5,-10"

Copy-Item backup\practice-data-backup.csv working\practice-data.csv -Force

Get-FileHash input\practice-data.csv, working\practice-data.csv, backup\practice-data-backup.csv
```

Success criteria: The invalid record is removed and the restored checksum matches the original.

Evidence:

- screenshots/02-invalid-modification.png
- screenshots/03-rollback-success.png

## 6. Recovery Procedure

Recovery is performed when the working dataset is accidentally deleted or lost.

1. Verify the availability and integrity of the backup.
2. Simulate deletion of the working file.
3. Confirm that the working file is missing.
4. Restore the file from the backup.
5. Verify the recovered file using SHA-256.
6. Save the recovered dataset in the output directory.

Commands:

```
Test-Path backup\practice-data-backup.csv

Remove-Item working\practice-data.csv

Test-Path working\practice-data.csv

Copy-Item backup\practice-data-backup.csv working\practice-data.csv

Get-FileHash input\practice-data.csv, working\practice-data.csv, backup\practice-data-backup.csv

Copy-Item working\practice-data.csv output\recovered-data.csv
```

Success criteria: The deleted file is restored and its checksum matches the original.

Evidence:

- screenshots/04-file-deleted.png
- screenshots/05-recovery-success.png

## 7. Validation Testing

| Test ID | Test Case            | Expected Result         |
| ------- | -------------------- | ----------------------- |
| T01     | Normal input         | Accept 24 valid records |
| T02     | Missing input        | Reject missing file     |
| T03     | Constraint violation | Reject negative values  |

Run the validation script using:

```
python scripts\validate.py
```

Actual results and pass/fail status are recorded in validation/validation-template.csv.

Evidence: screenshots/06-validation-tests.png

## 8. Recovery Workflow

Original Input → Working Copy → Backup → Simulated Failure → Rollback or Recovery → Integrity Verification → Recovered Output

## 9. Recovery Strategy

- Maintain separate backup copies.
- Verify backup integrity before restoration.
- Preserve original input files.
- Validate recovered data.
- Maintain evidence of recovery operations.
- Perform regular backup and recovery testing.

## 10. Assumptions

- All input data is synthetic.
- The project runs in a local simulation environment.
- The backup is available and undamaged.
- Numerical fields must contain non-negative values.
- Valid components are compute, storage and network.
- Valid environments are local and preview.

## 11. Limitations

- No live cloud infrastructure is used.
- Backup and recovery operations are performed manually.
- No automated backup scheduling is implemented.
- Local backups do not protect against complete disk failure.
- Recovery time and recovery point objectives are not measured.

## 12. Conclusion

This project demonstrates a reproducible approach to backup, rollback and recovery using local file operations, checksum verification and Python-based validation. The validation records and screenshots provide evidence for evaluating the success of the recovery procedures.
