#!/bin/bash
# Run from inside the finhub-skills-push/ directory after extracting
# Usage: cd finhub-skills-push && bash push.sh

REPO="https://github.com/danielnguyenfinhub/finhub-skills.git"

cd "$(dirname "$0")"
git init -b main
git remote add origin "$REPO"
git pull origin main --rebase 2>/dev/null
git add -A
git commit -m "feat: daniel-thinks-v2 v3.0.0 (39 frameworks) + 18 chained skills with Thinking Chain protocol"
git push -u origin main

echo ""
echo "✅ Pushed $(find . -name 'SKILL.md' | wc -l) skills to $REPO"
