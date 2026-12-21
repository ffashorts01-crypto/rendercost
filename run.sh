#!/usr/bin/env bash
# Local-only helper. Nothing here deploys or publishes.
set -e; cd "$(dirname "$0")"
case "$1" in
  data)    python3 scripts/build_data.py ;;
  collect) python3 scripts/collect.py "${@:2}" ;;
  build)   bash scripts/prepare_site.sh && (set -a; . ./launch.env; set +a; cd site && npx astro build) ;;
  serve)   (cd site && npx astro preview --host 127.0.0.1 --port 4321) ;;
  dev)     (cd site && npx astro dev --host 127.0.0.1) ;;
  *) echo "usage: ./run.sh data|collect [--only id,id] [--accept id]|build|serve|dev" ;;
esac
