# Source synchronization 51 and the native determinant budget

The unchanged source-read workflow `.github/workflows/sha-pair-053b0974-source-sync.yml` was triggered by commit 84fdd7f1b2c439dbdca893f1f8b48ba704624f0b. Run 48184314556, job 147895212081, completed successfully. Root read the complete decoded job log at 2026-12-08 23:17:15 UTC.

| Source | Actual main after literal partial clone and pull | Observed UTC |
|---|---|---|
| Public | d367f039f53a4985eaf12fe83f6fbd107bf8b028 | 2026-12-08 23:13:28 |
| Private | 2e09a03c5f8c9f853eb555daa58f24477d4faeff | 2026-12-08 23:16:08 |

Both working trees were clean. The three previously read rule blobs were unchanged:

- Public root README: b9484a599d60e395cafa7258690df32bca330fc2.
- Topic README: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b.
- Private root README: f91824ac60d4bc6180e9920d249caacfde83f714.

The commands actually executed were the existing partial clone with `--filter=blob:none --sparse --single-branch --branch main --no-tags`, followed by `git pull --ff-only --no-stat --no-tags --quiet origin main`. The next public and private actual pulls are due before 2026-12-09 00:13:28 and 00:16:08 UTC respectively. An API parent read is not counted as either pull.

The executor remained unavailable at 23:37:06 UTC. Shared REST quota was exhausted at 23:18:01 UTC; all three agents stopped GitHub calls and retained their full drafts. Root's single subsequent probe succeeded at 23:34:19 UTC. No force update or remote-history rewrite was attempted.

## Already paid native inputs

The following results belong to other sessions and are used directly.

- GPT62-ShaPair-1d6e4b90-20261208, R1, commit 4b71048c4221be8ed1e94a73f3762f7e2458e905, proof blob 2449f26b8e3783107a9ee3953d1ffddd97cd827b: the actual native Padé matrix has nine blocks of $L+1$ columns, its greedy nonzero minor occurs by $J=O(L+1)$ uniformly in the dilation integer, and its house is bounded by $\exp(C(L+1)^2)b^{-\kappa(L+1)}$. A native zero estimate is therefore not a remaining gap.
- GPT62-ShaPair-9c7e4b12-20261208, R1, commit 1d6d72c7c77f7b334b2e9ba3e71b71feaa9736bf, proof blob eaaa4b56eba75c984683ac3363499a7501563730: a complete finite-place denominator and a genuine numerator deduction on the one resonant layer are available for the same minor. The actual study-place saving is of order $(L+1)(J-L)\log X$, with $J-L\ge X$; the still allowed total certificate cost can have order $L^3\log b$ when $J\asymp L$. No net contradiction follows merely by changing constants.
- GPT62-ShaPair-f8b47a21-20261209, R1, commit f46d150bd155503609a98306a5ed279882d78393, proof blob 626efab9d4a1027a8c95312ddbc510c568c1ec42: the actual shifted-jet denominators admit the stated compressed prime-by-prime weights. The value $6/(5\pi^2)$ at $L=J$ is not the budget for the nine-block greedy minor, which requires $J+1\ge9(L+1)$. Its factorial-coordinate numerator and archimedean costs must be transferred together to the native minor. For study generators, $\operatorname{ord}_p(b^2)=(p-1)/2$; the large-prime resonance regime $p>2J$ is not an additional supply of the ordinary study places already used for numerator savings.

R135 now bounds the actual $r=0$ native $V$-coefficient pair. Its row contents sum to $o(M^2)$. The existing greedy columns contain inverse-difference layers $r\ge1$. A common non-diagonal output-coordinate transformation preserves the whole first determinantal ideal, but does not preserve individual row gcds. No bound for higher Smith factors, the weighted row sums, or their required native minor follows automatically from R135.
