#!/bin/bash
# English builds -> dist/chd/*.chd (one per disc), each unpacked again and compared with the build.
cd "$(dirname "$0")/.." || exit 1
T=work/chdx; fail=0
while IFS='|' read -r dir name; do
  free=$(df -m . | awk 'END{print $4}')
  [ "$free" -gt 3500 ] || { echo "STOP: only $free MB free, before $name"; exit 1; }
  out="dist/chd/$name.chd"
  chdman createcd -f -i "build/$dir/disc.gdi" -o "$out" >"$T.log" 2>&1 || { echo "FAIL create $name"; tail -3 "$T.log"; fail=1; continue; }
  rm -rf "$T"; mkdir -p "$T"
  chdman extractcd -i "$out" -o "$T/d.gdi" >"$T.log" 2>&1 || { echo "FAIL extract $name"; fail=1; }
  a=$(cd "build/$dir" && for f in track*; do shasum <"$f"; done); b=$(cd "$T" && for f in d*.bin d*.raw; do shasum <"$f"; done | sort)
  if [ "$(sort <<<"$a")" = "$b" ]; then s=ok; else s=DIFFERS; fail=1; fi
  rm -rf "$T"; echo "$s $(du -m "$out" | cut -f1)MB $name"
done <<'L'
sw1/s1d1|Sakura Wars (English v1.1) (Disc 1)
sw1/s1d2|Sakura Wars (English v1.1) (Disc 2)
sw2/s2d1|Sakura Wars 2 (English v1.1) (Disc 1)
sw2/s2d2|Sakura Wars 2 (English v1.1) (Disc 2)
sw2/s2d3|Sakura Wars 2 (English v1.1) (Disc 3)
sw3/s3d1|Sakura Wars 3 (English v1.1) (Disc 1)
sw3/s3d2|Sakura Wars 3 (English v1.1) (Disc 2)
sw3/s3d3|Sakura Wars 3 (English v1.1) (Disc 3)
sw4/s4|Sakura Wars 4 (English v1.1)
og/og1|The Struggles of Ichiro Ogami (English v1.1) (Disc 1)
og/og2|The Struggles of Ichiro Ogami (English v1.1) (Disc 2)
kn/kn|Sakura Wars Kinematron (English v1.0)
on/ont|Sakura Wars Online Teito (English v1.0)
on/onp|Sakura Wars Online Paris (English v1.0)
L
exit $fail
