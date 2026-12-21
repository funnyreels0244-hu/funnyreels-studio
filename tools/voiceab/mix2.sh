#!/usr/bin/env bash
# mix.sh + AAC-safe peaks: loudnorm target nudged so that after the 4x-oversampled peak catch (-2.6 dBFS) the mix is -14.0 LUFS
set -euo pipefail
V=$1; M=$2; S=$3; OUT=$4; T=-14
for it in 1 2 3; do
  R=$(MIX_LNTP=0 MIX_I=$T MIX_PEAK=0.74 bash "$(dirname "$0")/mix.sh" "$V" "$M" "$S" "$OUT")
  I=$(echo "$R" | sed -n 's/.*I: *\(-*[0-9.]*\) LUFS.*/\1/p')
  echo "pass $it target $T -> $R"
  D=$(python3 -c "print(round(-14-($I),2))"); python3 -c "import sys;sys.exit(0 if abs($D)<=0.2 else 1)" && break
  T=$(python3 -c "print(round($T+$D,2))")
done
