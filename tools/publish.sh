#!/bin/bash
# publish.sh KEY TAG : one public repo per game under second-save: a branch pub-KEY (main + README, docs/media, FUNDING) pushed as its main, then the GitHub release with the zip of dist/.
# Works in a separate worktree (work/pub/KEY), so main stays as it is. Needs work/pages/KEY/media (tools/trailer.py KEY shots|gif).
set -euo pipefail
cd "$(dirname "$0")/.."; R=$PWD; k=$1; tag=${2:-v1.0}; w=$R/work/pub/$k; py=$R/work/venv/bin/python
read -r slug zip title < <($py -c "import sys; sys.path.insert(0,'tools'); from pages import G; g=G['$k']; print(g['slug'], 'dist/%s-en-$tag.zip' % g['zip'], g['title'])")
orig=$($py -c "import sys; sys.path.insert(0,'tools'); from pages import G; print(G['$k']['title'])")
test -f "$zip"; test "$(stat -f %z "work/pages/$k/media/$slug.gif")" -le 1000000
if git rev-parse -q --verify "pub-$k" >/dev/null; then      # published before: go on from there, so that the push is a normal one
  [ -d "$w" ] || git worktree add -q "$w" "pub-$k"
  git -C "$w" merge -q --no-edit main
else git worktree add -q -b "pub-$k" "$w" main; fi
rm -rf "$w/docs/media"; mkdir -p "$w/docs/media" "$w/dist" "$w/work"; cp work/pages/"$k"/media/* "$w/docs/media/"; cp "dist/$k-sha1.md" "$w/dist/"
(cd "$w"; $py tools/pages.py "$k"; git add README.md docs/media; git diff --cached --quiet || git commit -qm "$orig: public page with screenshots

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>")
[ "${DRY:-}" ] && { echo "dry run: $w"; exit; }
gh repo view "second-save/$slug" --json name >/dev/null 2>&1 || gh repo create "second-save/$slug" --public --disable-wiki --description "English fan translation of $orig (Dreamcast) - xdelta patch and tools. No game data included."
git push -q "git@github.com:second-save/$slug.git" "pub-$k:main"
gh repo edit "second-save/$slug" --add-topic fan-translation,dreamcast,romhacking,sakura-wars,sakura-taisen
gh release view "$tag" -R "second-save/$slug" >/dev/null 2>&1 || gh release create "$tag" "$zip" -R "second-save/$slug" --title "$orig English $tag" --notes-file "$w/work/pages/$k-notes.md"
echo "https://github.com/second-save/$slug"
