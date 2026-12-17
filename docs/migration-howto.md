# Data Migration How-To (M19)

Use the `import_content` management command to bulk-import park data from UTF-8 CSV files.

## Command Syntax
```powershell
python manage.py import_content <type> <csv_path> [--dry-run] [--error-report errors.csv]
```
- `<type>`: `facilities`, `attractions`, or `activities`
- `--dry-run`: Validates rows and checks duplicates without writing to the database.
- `--error-report`: Path for the CSV error report (default: `import_errors.csv`).

## Sample Files
Sample CSVs are provided in `data/samples/` (clearly marked as sample data):
- `data/samples/facilities_sample.csv`
- `data/samples/attractions_sample.csv`
- `data/samples/activities_sample.csv`
