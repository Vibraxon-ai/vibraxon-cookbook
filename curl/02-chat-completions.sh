#!/usr/bin/env bash
set -euo pipefail

: "${VIBRAXON_API_KEY:?Set VIBRAXON_API_KEY before running this script}"
: "${VIBRAXON_MODEL:?Set VIBRAXON_MODEL to an ID returned by GET /v1/models}"
BASE_URL="${VIBRAXON_BASE_URL:-https://vibraxon.ai/v1}"

curl -sS "${BASE_URL}/chat/completions" \
  -H "Authorization: Bearer ${VIBRAXON_API_KEY}" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"${VIBRAXON_MODEL}\",
    \"messages\": [
      {\"role\": \"system\", \"content\": \"You are a concise engineering assistant.\"},
      {\"role\": \"user\", \"content\": \"Reply with one sentence confirming the gateway works.\"}
    ],
    \"temperature\": 0.2
  }"
echo
