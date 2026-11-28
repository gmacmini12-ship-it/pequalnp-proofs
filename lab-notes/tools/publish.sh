#!/bin/bash
# publish.sh UNIT : lean check via pnp.sh, commit on branch UNIT, push to fork, write ready json
set -e
S=/tmp/claude-0/-home-user/a5f08952-c7e9-5968-82c4-e4cff078c761/scratchpad
U=$1; F=lean/PEqualNP/Outside/$(echo $U | tr - _).lean
cd $S/pequalnp-proofs; export PATH=$S/bin:$HOME/.elan/bin:$PATH
mkdir -p $S/proofs_saved; cp $F $S/proofs_saved/
tools/pnp.sh check $U
cp $F $S/proofs_saved/$(basename $F).checked
git fetch -q --depth 1 origin main
git checkout -q -B $U FETCH_HEAD
git add $F
git -c user.name="gmacmini12-ship-it" -c user.email="gmacmini12-ship-it@users.noreply.github.com" commit -q -m "$U

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_016rKCfNoDu978oqZSrP3v1Z"
for i in 1 2 3 4; do git -c push.negotiate=true push -u fork $U && break; sleep $((2**i)); done
LEASE=$(python3 -I -c "import json;print(json.load(open('.pnp/$U.json'))['lease']['id'])")
PTS=$(python3 -I -c "import json;print(json.load(open('.pnp/$U.json'))['lease']['terms']['points'])")
python3 -I - "$U" "$F" "$LEASE" "$PTS" <<'PY'
import json,sys,urllib.parse,datetime
u,f,lease,pts=sys.argv[1:5]
title=u; body=f"Lease: {lease}"
url=f"https://github.com/open-goat/pequalnp-proofs/compare/main...gmacmini12-ship-it:pequalnp-proofs:{u}?expand=1&title={urllib.parse.quote(title)}&body={urllib.parse.quote(body)}"
d=dict(unit=u,branch=u,file=f,points=int(pts),lease=lease,title=title,body=body,pushed_at=datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),compare_url=url)
json.dump(d,open(f'/tmp/claude-0/-home-user/a5f08952-c7e9-5968-82c4-e4cff078c761/scratchpad/ready/{u}.json','w'),indent=1)
print('READY',url)
PY
git checkout -q --detach
