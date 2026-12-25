#!/bin/sh
# Ship the current tree to the production host.
set -eu
echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) deploy started" >> deploy.log
rsync -az --delete src/ deploy@releases.tally.invalid:/srv/tally/
ssh deploy@releases.tally.invalid 'systemctl restart tally'
