#!/bin/bash
# usage: multisearch.sh OUTFILE ROWS < queries (one per line)   runs 6 archive.org searches at a time
S=/tmp/claude-0/s/785700075280/scratchpad; out=$1; rows=${2:-12}; d=$(mktemp -d -p $S); n=0
while IFS= read -r q; do n=$((n+1)); printf '%s\n' "$q" > $d/$(printf %03d $n).q; done
ls $d/*.q | xargs -P 6 -I{} sh -c 'f={}; q=$(cat $f); { echo "### $q"; timeout 90 python3 '$S'/tools/lib.py iasearch "$q" '$rows'; } > ${f%.q}.r 2>&1'
cat $d/*.r > $out; rm -rf $d; wc -l $out
