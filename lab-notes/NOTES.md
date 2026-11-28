L-meta-32185 (edges 0-3 1-4 0-5 2-5 1-6 2-6 4-6 0-7 1-7 3-7 4-7 5-7 6-7)
- Low 11 certificate (free-NOT binary gate count) : work/cert32185.pkl, Lean-checked OK (TestLow.lean, ~6 s)
- tree3 (CEGAR cores up to 7) also gives only 11
- monotone witness 15 gates (verified 256 inputs):
  [('or',6,7),('or',4,8),('and',4,8),('and',1,9),('and',3,7),('or',2,7),('or',10,12),('or',5,7),('or',3,15),('or',5,6),('and',13,17),('and',0,16),('or',14,18),('or',11,19),('or',20,21)] out 22
- SAT: 12 no answer in 15 min, 13/14 no answer in 40 min
L-meta-17394 two crowns <=20: SAT 20/21/22 no answer in 30-35 min; known 23 (2x11+1).
L-meta-19043 (4x4 mask 5805, <=9): 10-gate circuits found (monotone and with NOT); 9 gates: SAT (with symmetry breaking) no answer in 50 min, SA no hit. See rep/.
L-meta-19061 encoder <=21: hand 22 (pairs/quads + odds), SAT multi-output 21/22 no answer in 50 min.
L-meta-19517 5x5 mask 7876468 <=10: hand 12 (no-read c0/c1 via NOT); SAT/SA no 10 in 30 min.
L-meta-19519 5x5 mask 3675834 <=10: SAT (sym-broken) 10 and 11 no answer in 50 min; annealing no hit.
L-meta-18380 MAJ7 <=21 with a NOT on a gate: base 20-gate AND/OR circuit (L_meta_18169); SA 4x1000 restarts and brute force (1 NOT subst + 1 rewiring) found nothing.
