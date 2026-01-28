#!/bin/bash
# Send PDF to Remarkable device
#
# Usage: send-to-remarkable.sh <pdf_path>
#
# Configure this script to use your preferred Remarkable upload tool.
# Examples:
#   - rmapi: rmapi put "$PDF_PATH"
#   - remarkable-cloud-upload: remarkable-cloud-upload "$PDF_PATH"
#   - Custom API: curl -X POST ...

set -e

PDF_PATH="$1"

if [ -z "$PDF_PATH" ]; then
    echo "Error: No PDF path provided" >&2
    exit 1
fi

if [ ! -f "$PDF_PATH" ]; then
    echo "Error: File not found: $PDF_PATH" >&2
    exit 1
fi

# TODO: Replace this with your actual Remarkable upload command
# Example with rmapi:
# rmapi put "$PDF_PATH"

echo "Would send: $PDF_PATH"
echo "Configure this script with your Remarkable upload tool"
