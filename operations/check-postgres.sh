#!/bin/sh
# Run only in a new container. No connections to a configured host database.
set -eu
repo=$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
umask 077
python3 "$repo/recovery/scripts/validate.py"
python3 "$repo/recovery/scripts/seed.py" > "$work/seed.sql"
# The bind-mounted synthetic seed is readable by the container's postgres UID.
# Its temporary parent stays private on the host.
chmod 644 "$work/seed.sql"
docker run --rm --network none --user postgres --cap-drop ALL \
  --security-opt no-new-privileges --entrypoint /bin/sh \
  --mount "type=bind,src=$repo/recovery,dst=/kit,readonly" \
  --mount "type=bind,src=$work/seed.sql,dst=/tmp/seed.sql,readonly" \
  postgres:17.11-bookworm@sha256:665dc7b37ac52a17e298511414c21d23ffa4e6a6ef6225b3e5d59c7afb35e994 -ec '
    dir=$(mktemp -d)
    export PGHOST="$dir"
    initdb -D "$dir/data" --no-locale --encoding=UTF8 --auth-local=trust --auth-host=reject > /dev/null
    pg_ctl -D "$dir/data" -o "-k $dir -c listen_addresses= -c unix_socket_permissions=0700" -l "$dir/server.log" -w start
    psql -Xq -v ON_ERROR_STOP=1 -d postgres -c "CREATE ROLE anon NOLOGIN" -c "CREATE ROLE authenticated NOLOGIN"
    createdb source_drill
    psql -Xq -v ON_ERROR_STOP=1 -1 -d source_drill \
      -f /kit/source/gameshow-lab/supabase/migrations/20261116191302_create_backstage_v01.sql \
      -f /kit/source/gameshow-lab/supabase/schema/demo_persona_dotes_v01.sql
    psql -Xq -v ON_ERROR_STOP=1 -d source_drill -f /tmp/seed.sql > /dev/null
    psql -X -v ON_ERROR_STOP=1 -d source_drill -f /kit/scripts/check-source-rebuild.sql
    pg_dump -Fc -d source_drill -f "$dir/synthetic.dump"
    createdb restored_drill
    pg_restore --single-transaction --exit-on-error -d restored_drill "$dir/synthetic.dump"
    psql -X -v ON_ERROR_STOP=1 -d restored_drill -f /kit/scripts/check-source-rebuild.sql
    psql -XAt -d restored_drill -c "SELECT version()"
    echo "PASS: source rebuild and fictional pg_dump/pg_restore; both passed RLS, grants and exact audience checks"
  '
