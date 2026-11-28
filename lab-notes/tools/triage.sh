#!/bin/bash
# triage.sh N : take up to N units; solve one-NOT prove units with the pipeline
S=/tmp/claude-0/-home-user/a5f08952-c7e9-5968-82c4-e4cff078c761/scratchpad
cd $S/pequalnp-proofs; export PATH=$S/bin:$HOME/.elan/bin:$PATH PNP_MODEL=claude-opus-5-5
for t in $(seq 1 $1); do
  sleep 6
  out=$(tools/pnp.sh next --kind prove 2>&1)
  u=$(echo "$out" | grep -oE "^UNIT +L-[a-z]+-[0-9]+" | awk '{print $2}')
  [ -z "$u" ] && { echo "$t none: $(echo "$out" | head -1 | cut -c1-120)"; sleep 60; continue; }
  f=lean/PEqualNP/Outside/$(echo $u | tr - _).lean
  title=$(echo "$out" | grep "^UNIT" | cut -c12-160)
  st=$(python3 -I -c "import json;print(json.load(open('.pnp/$u.json'))['gap'].get('statement','')[:200].replace(chr(10),' '))" 2>/dev/null)
  if echo "$st" | grep -qE "^\(?∃ .{0,40}Circuit.{0,80}size ≤" && ! echo "$title" | grep -qE "32 by 32|128 by 128|64 by 64|projective plane of order 3|projective pla|bipartite graph with mask"; then
    echo $u > $S/current_unit; echo "$t EXISTS $u $title"; exit 0
  fi
  if echo "$title" | grep -q "one NOT gate saves nothing"; then
    echo $u > $S/current_unit; echo "$t TRY $u $title"
    if (cd $S/work && timeout 400 python3 solve.py $u 200 > solve_$u.log 2>&1); then
      echo "SOLVED $u"; tail -2 $S/work/solve_$u.log
      if $S/work/publish.sh $u > $S/work/publish_$u.log 2>&1; then echo "PUBLISHED $u"; grep READY $S/work/publish_$u.log; exit 0
      else echo "PUBLISH FAILED $u"; tail -5 $S/work/publish_$u.log; exit 1; fi
    fi
    echo "  no: $(tail -1 $S/work/solve_$u.log)"
    tools/pnp.sh release $u out_of_time >/dev/null 2>&1; rm -f $f; echo "" > $S/current_unit
  elif echo "$title" | grep -qiE "no circuit|every fan-in|projective pla|Rung 0|can share|witness circuit|circuits design|sheared|cyclic keys|negation bound|ranked cyclic|bipartite graph with mask"; then
    echo "$t skip $u $title"; tools/pnp.sh release $u other >/dev/null 2>&1; rm -f $f
  elif ! echo "$title" | grep -qiE "rectangle|fooling|Majority|majority|threshold|at most [0-9]+ AND|Fano plane: a circuit|5 by 5|4 by 4|6 by 6|is represented|witness|explicit"; then
    echo "$t skip $u $title"; tools/pnp.sh release $u other >/dev/null 2>&1; rm -f $f
  else
    echo $u > $S/current_unit; echo "$t REVIEW $u $title"; exit 0
  fi
  if false; then
    echo "$t skip $u $title"; tools/pnp.sh release $u other >/dev/null 2>&1; rm -f $f
  fi
done
