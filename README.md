# Futoshiki Blitz — Fastest Inequality Grid Solver

[![make.fun](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/Diamondpeter/futoshiki-blitz-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/Diamondpeter/futoshiki-blitz-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

Bitmask domains with queue-driven propagation: singletons clear their
row/column peers, every inequality pushes bounds through empty cells
both ways, and hidden singles are assigned per row/column. Branching
picks the fewest-candidates cell, values ascending, copying the small
domain list. Reads `/input/<id>.in`, writes `/output/<id>.out`
(env dirs honoured for local grading), stdlib only, deterministic.

Local: all 3 public examples exact (practice file 31 puzzles in
~0.05s); a self-generated batch of 32 hard 8x8 puzzles in ~0.28s.

Entry: [make.fun bounty](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
