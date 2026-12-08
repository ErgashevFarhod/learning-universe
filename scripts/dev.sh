#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
if [ "${1:-}" = '--sqlite' ]; then
  export LU_SQLITE=1
elif [ -n "${1:-}" ]; then
  echo 'Usage: bash scripts/dev.sh [--sqlite]'
  exit 1
fi
if [ -f .env ]; then
  set -a
  source .env
  set +a
fi
export DJANGO_DEBUG=1
if [ ! -x backend/.venv/bin/python ] || [ ! -d frontend/node_modules ]; then
  echo 'Install dependencies first; see README.md.'
  exit 1
fi
backend/.venv/bin/python backend/manage.py migrate
backend/.venv/bin/python backend/manage.py seed_example_lesson
backend/.venv/bin/python backend/manage.py runserver 127.0.0.1:8000 --noreload &
backend_pid=$!
node frontend/node_modules/vite/bin/vite.js frontend --host 127.0.0.1 --strictPort &
frontend_pid=$!
cleanup() {
  kill "$backend_pid" "$frontend_pid" 2>/dev/null || true
}
trap cleanup EXIT
trap 'exit 130' INT TERM
printf '\nLocal app: http://127.0.0.1:5173/\nKeep this terminal open. Ctrl+C stops both servers.\n'
# Stop the companion process if either service exits unexpectedly.
while kill -0 "$backend_pid" 2>/dev/null && kill -0 "$frontend_pid" 2>/dev/null; do
  sleep 1
done
exit 1
