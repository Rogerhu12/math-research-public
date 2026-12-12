# Shallow Hurwitz pairs at supersingular reductions

**Numerical evidence only.** [Public Actions run 49010489942](https://github.com/Rogerhu12/math-research-public/actions/runs/49010489942), job 150748184024, completed successfully. The source was commit `42d2ca83cc5d287ef263c405de649c4d52b82ca9`. Run [hurwitz_pair_272e.py](../scripts/hurwitz_pair_272e.py) under Python 3 without arguments and send its standard output unchanged to `hurwitz-pairs.jsonl`. The output SHA-256 reported in the job was

`fcb4ed2237070931d63c360744f799f224598fcb4715a42ca5339a5c5fe4cb2a`.

The fixed prime list was $41,43,47,53,59,61,67,71$. The script used all $j\in\mathbf F_p$ giving trace zero on the indicated model, with $(A,B)=(0,1),(1,0)$ at the two special values and the least residues of $(3t,2t)$ for $t=j/(1728-j)$ otherwise. The second lift is obtained by adding $(6p B,-4p A^2(3^{-1}\bmod p))$. The two lists agree for every tested model. Every entry for even $4\le a<(p+1)/2$ was zero.

This run was queued before the [isogeny identity](../results/R2119-the-isogeny-identity-and-automatic-vanishing-of-the-entire-shallow-hilbert-test.md) proved automatic vanishing. It contributes no additional exclusion or precision and we retain no generated dataset.
