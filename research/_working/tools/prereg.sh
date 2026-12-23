#!/bin/bash
# usage: prereg.sh N    commits ONLY research/uncredited/hypotheses.csv, before any evidence is read, so the criteria are time-stamped
set -e
cd /home/user/Cl-Research-uncredited-Ancient-Indian-Science
case "$1" in [1-7]) ;; *) echo "field number 1-7"; exit 1;; esac
[ "$(git branch --show-current)" = "claude/relaxed-rubin-us3wc8" ] || { echo "wrong branch"; exit 1; }
git add research/uncredited/hypotheses.csv
git commit -q -m "क्षेत्र $1: परिकल्पनाएँ और कसौटियाँ, प्रमाण देखने से पहले दर्ज

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01CkviqXWv6trJMQhapnb2AE" -- research/uncredited/hypotheses.csv
git log --oneline -1
