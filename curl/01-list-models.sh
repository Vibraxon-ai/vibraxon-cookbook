#!/usr/bin/env bash
set -euo pipefail

: "${VIBRAXON_API_KEY:?Set VIBRAXON_API_KEY before running this script}"
BASE_URL="${VIBRAXON_BASE_URL:-https://vibraxon.ai/v1}"

curl -sS "${BASE_URL}/models" \
  -H "Authorization: Bearer ${VIBRAXON_API_KEY}"
echo
