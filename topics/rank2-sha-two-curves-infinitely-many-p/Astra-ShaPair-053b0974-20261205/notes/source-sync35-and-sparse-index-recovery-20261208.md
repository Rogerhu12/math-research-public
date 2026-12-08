# Actual source-sync35 and the sparse-index recovery

The existing read-only workflow was requested by db416b59a87fa1e319607f9f10f054d4001c21a1 during the native executor outage. Run48044885327, job147403368673 completed successfully on 2026-12-08 at 10:59:57 UTC. Root read the entire decoded 7379-byte log, whose SHA256 is c6eea3b5356ef51dd0e29319a28b63d5e70eda44a2f4d37c02b5ad23d3106cb2.

| Repository | Actual sparse clone and literal pull | Observed UTC |
|---|---|---|
| math-research-public | 795bbe83ddecafb6b24386254658f6b5aedfba17 | 2026-12-08 10:58:05 |
| math-research | 553554c9acaf9d416af8e668b53f8ad240f70ac0 | 2026-12-08 10:59:56 |

Both trees were clean. Public root b9484a599d60e395cafa7258690df32bca330fc2, topic 4efd0d91f756df1546b584bfcb5a0b57dd2a821b, private root f91824ac60d4bc6180e9920d249caacfde83f714 remain the read rule versions. The request is distinct from these actual execution receipts. The next private actual pull is due before 11:59 UTC.

Native publication resumed after reconnection. R57.68 was pushed as e736b59d3cb10f1c24f17350235dcae9d54eb27c. R57.69 met several concurrent non-fast-forward rejections, each immediately followed by literal pull --rebase. A subsequent rebase failed while writing the index because the shared workspace volume was nearly full; no competing process was using this checkout. The preserved complete proof still had Git blob d07f1e418474f23664c9d686350621d76c61b778.

Root reapplied this checkout's existing sparse cone with --sparse-index, shrinking its index from 28285985 to 197123 bytes, without deleting other work. Only the six intended own-session files were staged. The exact interrupted patch was committed with its original message, the existing rebase was continued, and literal pull --rebase/push completed. The successful R57.69 is f1810fba6db4a6c115bf2b2e35fc0c73f39969e2; origin/main read before this final push was 8dafe86555825f27179dfc95063dae7d18b297d6 at 11:03:53 UTC. The tree was clean. There was no force push.

The two proofs and their mathematical limits were posted in issue85/comment7515005231. Root also read in full the 9c7e4b12 R1 at 1d6d72c7c77f7b334b2e9ba3e71b71feaa9736bf, and the stopped 94578025 session's R39, Git blob9382cf381b973b0e7104e7f95b0f9f7e95a8e8d7. The latter is used as registered; its actual full-modulus cycle remains unproved nonzero. R70's newly used Lubin--Tate and Weil-unit formulations were checked directly against Milne's Chapter I Propositions2.14,3.4 and Theorem3.6, and Flynn--Shnidman's published §§2.3–3.1. These inputs construct or read the original classes and do not supply their nonvanishing.
