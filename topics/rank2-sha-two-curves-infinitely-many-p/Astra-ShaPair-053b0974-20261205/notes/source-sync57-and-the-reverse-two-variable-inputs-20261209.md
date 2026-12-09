# Source sync 57 and the reverse two-variable published inputs

The read-only source workflow was triggered by `b735c591e95e56cad724824fda4398beb7eed285`, run `48221872363`, job `148023814209`. Root read the complete decoded job log at 2026-12-09 03:39:14 UTC. Both repositories were actually partially cloned with `--filter=blob:none --sparse --single-branch --branch main --no-tags`, and each clone then ran the literal `git pull --ff-only --no-stat --no-tags --quiet origin main`. These are actual pull receipts, not API-head checks.

| Repository | Actual pulled and rule-read commit | Observed UTC | Status |
| --- | --- | --- | --- |
| Rogerhu12/math-research-public | `e95494f2592ee7ede7a18ef6ce2466f2621389b9` | 2026-12-09 03:35:39 UTC | clean; rules unchanged |
| Rogerhu12/math-research | `2c5e79a1d47bb4cfff924f19d19d14f16d43b0fd` | 2026-12-09 03:38:42 UTC | clean; rules unchanged |

The public root README remains `b9484a599d60e395cafa7258690df32bca330fc2`; the topic README remains `4efd0d91f756df1546b584bfcb5a0b57dd2a821b`; the private root README remains `f91824ac60d4bc6180e9920d249caacfde83f714`. There was no rule-content difference to read. Both pulls fall inside the hour after source56. The next deadlines are 04:35:39 and 04:38:42 UTC; trigger source58 around 04:25 UTC to allow for API backoff and actual clone duration.

REST quota was exhausted at 03:15:47 UTC. Single probes at 03:19:58 and 03:23:20 still returned 403; a fresh-main request succeeded at 03:33:35. The source refresh was the first resumed mutation. The first ref update returned an unknown GraphQL failure while main advanced; a fresh-parent rebuild then succeeded. R155 was pushed as `deed8f565c5cc304ad237e692ba9e5a02e41bc9a`. Its issue85 comment received secondary content-creation limiting at 03:34; the complete report was retained and successfully sent at 03:40:02 UTC, issue85 comment7539498442. This does not affect the completed proof commit or the successful actual pulls.

## Published inputs for the ongoing original reverse-center calculation

[Kataoka, Tokyo J. Math. 45 (2022), 237–261](https://doi.org/10.3836/tjm/1502179347), [author text](https://arxiv.org/pdf/2008.02967), Corollary 5.3 and its proof, supplies projective dimension at most one over the two-variable regular Iwasawa algebra for the full S-ramified module, including minimal S consisting of one p-adic place. Its general finite abelian extension is not restricted to conductor prime to p. The exact Fitting formula retains a shifted local factor; it must not be discarded when identifying our branch. The earlier [Fitting invariants paper](https://arxiv.org/pdf/2006.04789), Proposition 5.15 and the end of §5.5, gives the relevant algebraic origin and passage to smaller S. Root read both passages.

[Agboola–Howard, Ann. Inst. Fourier 56 (2006), 1001–1048](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf), Theorem 2.1.4 and Corollary 2.1.5, distinguishes the two CM types: the connected-type Katz measure twisted by the opposite Tate character has zero anticyclotomic restriction when the original sign is positive. Root checked the actual twists in the printed statement. The comparison for our two curves must still retain the same tame character, arithmetic center, periods and local Euler factors.

These are published inputs to the continuing proof. They do not supply an upper p-adic valuation bound on infinitely many varying study primes. R155 already identifies the original complete one-variable reverse integral. R157's complete finite-character calculation and R159's two-variable comparison are prepared separately; neither is recorded here as a horizontal nonvanishing theorem.
