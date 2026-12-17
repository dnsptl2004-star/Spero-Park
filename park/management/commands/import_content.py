"""Management command to import facilities, attractions, or activities from CSV (M19)."""
import csv
from pathlib import Path
from django.core.management.base import BaseCommand, CommandError
from django.utils.text import slugify
from park.models import Activity, Attraction, Facility


class Command(BaseCommand):
    help = 'Import park content (facilities, attractions, activities) from a CSV file.'

    def add_arguments(self, parser):
        parser.add_argument('content_type', choices=['facilities', 'attractions', 'activities'])
        parser.add_argument('csv_path', type=str)
        parser.add_argument('--dry-run', action='store_true', help='Validate without saving to database.')
        parser.add_argument(
            '--error-report',
            type=str,
            default='import_errors.csv',
            help='Path to write validation error report CSV.',
        )

    def handle(self, *args, **options):
        ctype = options['content_type']
        csv_path = Path(options['csv_path'])
        dry_run = options['dry_run']
        error_report_path = Path(options['error_report'])

        if not csv_path.exists():
            raise CommandError(f'CSV file not found: {csv_path}')

        created_count = 0
        skipped_count = 0
        errors = []

        with csv_path.open('r', encoding='utf-8-sig', newline='') as f:
            reader = csv.DictReader(f)
            for idx, row in enumerate(reader, start=2):
                name = (row.get('name') or '').strip()
                description = (row.get('description') or '').strip()
                if not name or not description:
                    errors.append({'row': idx, 'name': name, 'error': 'Missing required name or description'})
                    continue

                slug = slugify(name)
                if ctype == 'facilities':
                    if Facility.objects.filter(slug=slug).exists():
                        skipped_count += 1
                        continue
                    if not dry_run:
                        Facility.objects.create(
                            name=name,
                            slug=slug,
                            category=(row.get('category') or 'other').strip(),
                            description=description,
                            location_note=(row.get('location_note') or '').strip(),
                        )
                elif ctype == 'attractions':
                    if Attraction.objects.filter(slug=slug).exists():
                        skipped_count += 1
                        continue
                    if not dry_run:
                        Attraction.objects.create(
                            name=name,
                            slug=slug,
                            category=(row.get('category') or 'garden').strip(),
                            description=description,
                        )
                elif ctype == 'activities':
                    if Activity.objects.filter(slug=slug).exists():
                        skipped_count += 1
                        continue
                    if not dry_run:
                        Activity.objects.create(
                            name=name,
                            slug=slug,
                            timing=(row.get('timing') or '7:00 AM – 6:00 PM').strip(),
                            age_limit=(row.get('age_limit') or 'All ages').strip(),
                            fee_info=(row.get('fee_info') or 'Free').strip(),
                            description=description,
                        )
                created_count += 1

        if errors:
            with error_report_path.open('w', encoding='utf-8', newline='') as ef:
                writer = csv.DictWriter(ef, fieldnames=['row', 'name', 'error'])
                writer.writeheader()
                writer.writerows(errors)
            self.stdout.write(self.style.WARNING(f'Wrote {len(errors)} errors to {error_report_path}'))

        mode = '[DRY-RUN] ' if dry_run else ''
        self.stdout.write(
            self.style.SUCCESS(
                f'{mode}Import complete: {created_count} created, {skipped_count} duplicates skipped, {len(errors)} errors.'
            )
        )
