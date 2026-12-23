#!/bin/bash
# हर 20 मिनट पर चालू क्षेत्र के टुकड़े, टिप्पणियाँ और जाँच-काग़ज़ रेपो में सहेजता है (केवल इसी शाखा पर)।
# प्रयोग: autosave.sh <क्षेत्र-अंक> <फ़ोल्डर> [कितनी बार] [अंतराल सेकंड]
N=$1; F=$2; K=${3:-5}; T=${4:-1200}
S=/tmp/claude-0/s/785700075280/scratchpad
G=/home/user/Cl-Research-uncredited-Ancient-Indian-Science
B=claude/relaxed-rubin-us3wc8
cd "$G" || exit 1
for i in $(seq 1 "$K"); do
  sleep "$T"
  [ -e "$S/work0$N/STOP" ] && { echo "रोका गया"; exit 0; }
  [ "$(git rev-parse --abbrev-ref HEAD)" = "$B" ] || { echo "दूसरी शाखा, कुछ नहीं किया"; exit 1; }
  mkdir -p research/_working/work0$N research/_working/notes/$F
  for d in pieces check orders calc; do [ -d "$S/work0$N/$d" ] && tar -C "$S/work0$N" --exclude='*.tmp' --exclude='__pycache__' -cf - "$d" | tar -C research/_working/work0$N -xf -; done
  [ -d "$S/notes/$F" ] && tar -C "$S/notes" --exclude='*.tmp' -cf - "$F" | tar -C research/_working/notes -xf -
  # कोई बहुत बड़ी फ़ाइल न जाए
  find research -size +5M -newer CLAUDE.md -print | head -3
  git add research
  if ! git diff --cached --quiet; then
    git commit -q -m "WIP क्षेत्र $N: अब तक के टुकड़े सहेजे" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01CkviqXWv6trJMQhapnb2AE" && git push -q -u origin "$B" 2>&1 | tail -1
    echo "$(date -u +%H:%M) सहेजा: $(git log -1 --format=%h), मामले $(ls $S/work0$N/pieces/ka $S/work0$N/pieces/kha 2>/dev/null | grep -c md)"
  else echo "$(date -u +%H:%M) कुछ नया नहीं"; fi
done
