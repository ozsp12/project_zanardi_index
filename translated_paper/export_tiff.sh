#!/bin/sh
# Run from the directory containing plates.tex. Requires pdfLaTeX and Poppler.
set -eu
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
pdflatex -halt-on-error -interaction=nonstopmode -output-directory="$work" plates.tex
for index in 1 2 3 4 5 6 7 8 9 10
do
    pdftoppm -f "$index" -l "$index" -singlefile -r 1200 -gray -tiff -tiffcompression deflate \
        "$work/plates.pdf" "$work/fig$index"
    mv "$work/fig$index.tif" "figures/fig$index.tiff"
done
