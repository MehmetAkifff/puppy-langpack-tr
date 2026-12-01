#!/bin/sh
# Build langpack_tr-<version>.pet from po/*.tr.po and keymaps/.
# Needs: msgfmt, tar, gzip, md5sum (or md5 on macOS).
set -e
cd "$(dirname "$0")"
V=${1:-$(date +%Y%m%d)}
N=langpack_tr-$V
rm -rf build && mkdir -p build/$N/usr/share/locale/tr/LC_MESSAGES build/$N/lib/keymaps
for po in po/*.tr.po; do
  d=$(basename "$po" .tr.po)
  msgfmt -c -o build/$N/usr/share/locale/tr/LC_MESSAGES/$d.mo "$po"
done
cp keymaps/*.gz build/$N/lib/keymaps/
cd build
SZ=$(du -sk $N | cut -f1)
echo "$N|langpack_tr|$V||Setup|${SZ}K||$N.pet||Turkish language pack (Türkçe dil paketi)|||" > $N/pet.specs
COPYFILE_DISABLE=1 tar -c -f $N.tar $N
gzip -9 $N.tar
if command -v md5sum >/dev/null; then SUM=$(md5sum $N.tar.gz | cut -d' ' -f1); else SUM=$(md5 -q $N.tar.gz); fi
printf %s "$SUM" >> $N.tar.gz   # PET = tar.gz + md5 of the tar.gz (same as tgz2pet)
mv $N.tar.gz $N.pet
echo "build/$N.pet"
