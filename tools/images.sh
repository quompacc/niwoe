#!/bin/sh
# Builds the web images from the source screenshots (1600x900 JPEG).
#
#   tools/images.sh <folder with the source JPEGs>
#
# For every source picture it writes 800 and 1600 px wide versions as AVIF,
# WebP and JPEG to assets/img/. Needs ffmpeg (libaom-av1) and ImageMagick 7.
# The results are committed; the site itself has no build step.
set -eu

src=${1:?folder with the source JPEGs}
out=$(dirname "$0")/../assets/img
mkdir -p "$out"

for f in "$src"/*.jpg; do
	name=$(basename "$f" .jpg)
	for w in 800 1600; do
		base="$out/$name-$w"
		magick "$f" -resize "${w}x" -strip -quality 82 -interlace JPEG \
			-sampling-factor 4:4:4 "$base.jpg"
		magick "$f" -resize "${w}x" -strip -quality 80 \
			-define webp:method=6 "$base.webp"
		# 4:4:4 keeps thin coloured lines and small text in the
		# screenshots clean.
		magick "$f" -resize "${w}x" -strip png:- |
			ffmpeg -hide_banner -loglevel error -y -f image2pipe -i - \
				-c:v libaom-av1 -still-picture 1 -crf 30 -cpu-used 3 \
				-pix_fmt yuv444p "$base.avif"
	done
done
ls -l "$out"
