#!/usr/bin/env bash
# Regenerates the PDF from source.html. Requires wkhtmltopdf.
set -e
wkhtmltopdf --enable-local-file-access source.html formal-systems-engineering-workbook.pdf
echo "Built formal-systems-engineering-workbook.pdf"
