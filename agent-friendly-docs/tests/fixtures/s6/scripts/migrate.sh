#!/bin/sh
# Apply every pending migration to the reporting database.
set -eu
echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) migrate started" >> migrate.log
for f in migrations/*.sql; do
  psql "postgresql://migrator@reporting-db.tally.invalid/reporting" -v ON_ERROR_STOP=1 -f "$f"
done
