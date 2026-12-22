#!/bin/sh
# Search the skills installed on this machine by name, description and metadata.
#
#   sh search-skills.sh [-n COUNT] WORDS...
#
# Prints the best matches, one per block: score, name, plugin, description and path.
# It reads every SKILL.md it finds in the places coding agents install skills:
#   - the plugins installed next to this one (any marketplace or bundle folder)
#   - project folders: .claude/skills, .agents/skills, .opencode/skills, .cursor/skills, .pi/skills
#   - user folders: ~/.claude/skills, ~/.claude/plugins, ~/.agents/skills,
#     ~/.config/opencode/skills, ~/.cursor/skills, ~/.cursor/plugins, ~/.pi/agent/skills
#   - any extra folders in CONDITOR_SKILL_PATHS, separated by colons
# A match is a skill installed on this machine; load it only if this session lists it.
# Plain POSIX sh, find and awk: no other runtime is needed.

count=8
if [ "$1" = "-n" ]; then
  case $2 in ''|*[!0-9]*|0) echo "search-skills.sh: -n needs a positive number" >&2; exit 2 ;; esac
  count=$2; shift 2
fi
if [ $# -eq 0 ]; then
  echo "usage: sh search-skills.sh [-n COUNT] WORDS..." >&2
  exit 2
fi
query=$*

here=$(cd "$(dirname "$0")" && pwd)
plugin_root=$(cd "$here/../../.." && pwd)   # scripts -> system -> skills -> plugin

# Plugins installed next to this one. In a versioned cache (<marketplace>/<plugin>/<version>/)
# the siblings are two levels up; in a plain bundle folder (<bundles>/<plugin>/), one.
roots=$(dirname "$plugin_root")
case $(basename "$plugin_root") in
  [0-9]*.*) roots=$(dirname "$roots") ;;
esac
roots="$roots:.claude/skills:.agents/skills:.opencode/skills:.cursor/skills:.pi/skills"
roots="$roots:$HOME/.claude/skills:$HOME/.claude/plugins:$HOME/.agents/skills"
roots="$roots:${XDG_CONFIG_HOME:-$HOME/.config}/opencode/skills:$HOME/.cursor/skills:$HOME/.cursor/plugins"
roots="$roots:$HOME/.pi/agent/skills"
[ -n "$CONDITOR_SKILL_PATHS" ] && roots="$roots:$CONDITOR_SKILL_PATHS"

list_files() {
  old_ifs=$IFS; IFS=:
  for root in $roots; do
    # -L follows linked skill folders; depth 8 reaches <cache>/<marketplace>/<plugin>/<version>/skills/<name>.
    [ -d "$root" ] && find -L "$root" -maxdepth 8 -name SKILL.md -path '*/skills/*' 2>/dev/null
  done
  IFS=$old_ifs
}

list_files | awk '!seen[$0]++' | while IFS= read -r file; do
  awk -v file="$file" '
    { sub(/\r$/, "") }
    NR == 1 && $0 != "---" { exit }
    NR > 1 && $0 == "---" { done = 1 }
    done { exit }
    /^name:/ { sub(/^name:[ ]*/, ""); gsub(/^["\047]|["\047][ ]*$/, ""); name = $0; key = ""; next }
    /^description:/ {
      sub(/^description:[ ]*/, ""); sub(/^[>|]-?[ ]*/, ""); desc = $0; key = "d"; next
    }
    /^  [a-z-]+:/ && key != "d" {
      line = $0; sub(/^ +/, "", line)
      if (line ~ /^(domain|stack|phase|kind|scope|invocation):/) meta = meta " " line
      next
    }
    /^[ \t]+[^ \t]/ && key == "d" { line = $0; sub(/^[ \t]+/, "", line); desc = desc " " line; next }
    /^disable-model-invocation:[ ]*true/ { user = 1 }
    /^user-invocable:/ { key = "" ; next }
    /^[a-z-]+:/ { key = "" }
    END {
      gsub(/\t/, " ", desc); gsub(/^["\047]|["\047]$/, "", desc)
      if (name != "") printf "%s\t%s\t%s\t%s\t%s\n", name, file, desc, meta, user
    }
  ' "$file"
done | awk -F '\t' -v query="$query" -v count="$count" '
  # Rank by the rarer words: a word most skills mention ("use", "user") counts little.
  # A word matches a whole word or its plural; from four letters it also matches the start
  # of one ("bug" finds "bugs" and "postgres" finds "postgresql", but "ui" not "build").
  function words(s) { s = tolower(s) " "; gsub(/[^a-z0-9+#.]+/, " ", s); gsub(/\.+ /, " ", s); return " " s }
  function match_word(s, w) { return length(w) < 4 ? index(s, " " w " ") || index(s, " " w "s ") : index(s, " " w) }
  BEGIN {
    m = split(words(query), all, " ")
    for (i = 1; i <= m; i++) if (length(all[i]) > 1 && !(all[i] in asked)) { asked[all[i]]; q[++n] = all[i] }
    split("a an and the for with of to in on or is be use when what how this that from by", s, " ")
    for (i in s) stop[s[i]] = 1
  }
  $4 ~ /kind: (activity|workflow|system)/ { next }
  !seen[$1 "\t" $3]++ {
    rows++; name[rows] = $1; path[rows] = $2; desc[rows] = $3; meta[rows] = $4; user[rows] = $5
    title[rows] = words($1); text[rows] = words($1 " " $3 " " $4)
    for (i = 1; i <= n; i++) if (match_word(text[rows], q[i])) df[q[i]]++
  }
  END {
    for (r = 1; r <= rows; r++) {
      score = 0; hits = 0
      for (i = 1; i <= n; i++) {
        w = q[i]
        if ((w in stop) || !match_word(text[r], w)) continue
        weight = log((rows + 1) / df[w]); hits++
        score += weight; if (match_word(title[r], w)) score += weight
      }
      if (hits == 0) continue
      p = path[r]; if (!sub(/\/skills\/[^\/]+\/SKILL\.md$/, "", p)) sub(/\/[^\/]+\/SKILL\.md$/, "", p)
      k = split(p, parts, "/"); plugin = parts[k]
      if (plugin ~ /^[0-9]+\.[0-9]/ && k > 1) plugin = parts[k - 1]
      if (plugin ~ /^\./ || path[r] ~ /\/(\.claude|\.agents|opencode|\.opencode|\.cursor|\.pi(\/agent)?)\/skills\//) plugin = "skills folder"
      d = desc[r]; sub(/^ +/, "", d); if (length(d) > 220) d = substr(d, 1, 217) "..."
      note = (user[r] == 1 || meta[r] ~ /invocation: user/) ? " (the user starts it)" : ""
      printf "%.1f\t%s\t%s\t%s\t%s\t%s\n", score, name[r], plugin, note, d, path[r]
    }
  }
' | sort -t "$(printf '\t')" -k1,1gr -k2,2 | head -n "$count" | awk -F '\t' -v query="$query" '
  NR == 1 { top = $1 }
  $1 < top / 3 { next }
  { shown++; names = names (shown > 1 ? ", " : "") $2; printf "%s  %s  [%s]%s\n    %s\n    %s\n", $1, $2, $3, $4, $5, $6 }
  END {
    if (shown == 0) {
      print "No installed skill matches. Use primary sources, and copy this line into this step'"'"'s entry under ## Expertise by step:"
      print "  - <step>: searched " query "; none found; primary sources: <which>"
      exit
    }
    print ""
    print "Next: read each skill above that fits this step before writing (skip those the user starts), then copy this line into this step'"'"'s entry under ## Expertise by step in the work record and fill it in:"
    print "  - <step>: searched " query "; loaded: <those read>; not loaded: <the rest of " names ", each with its reason>"
  }
'
