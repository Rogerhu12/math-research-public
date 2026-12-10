# Independent node loads recover the missing 357th positive direction

**R634, proved for the signed comparison.** Use the same two original cells, 1216 and 3159, in the complete 4119-cell material comparison. Give each end its own 357 Euclidean coordinates (355 physical heights in the previously encoded two-node basis and two original border slots). For the resulting 714-square comparison $S(E)$ after the physical and witness eliminations, with the entire [original witness range](R634-before-eliminating-the-whole-witness-ball.md) $-eI\le E\le eI$, one fixed 357-plane has
$$
 S(E)>.00083534040 I
$$
on that plane. A second fixed 357-plane has $S(E)<-.00087441497 I$. Thus the inertia is exactly $(357,357,0)$ and the inverse norm is below 1197.117. In particular one can choose independent southern and northern matrices of trial columns (the two halves of an orthonormal frame of the first plane) without imposing the old polar rotation. Each half has norm at most one. This result uses a new computation; it does not lift positive directions from the smaller, already paired comparison.

## Construction

[Independent columns](../notes/r508_physical_material_integral/r634_independent_terminal_directions.py) use the same [five material stretches and signed closures](../notes/r508_physical_material_integral/r634_common_nodal_turns.py), with $K=357$ and $P=714$ active endpoint sources. In place of the two old maps from the common input use respectively $[I_K,0]$ and $[0,I_K]$. In particular the two northern scalar reads now occupy columns 712 and 713 in zero-based indexing. The old minus signs in the upper scalar comparison, the factors $1/2$ for the split field, and the unhalved direct border readings all remain. In each directed form, inserting a passive endpoint load only after the local interior elimination is exact for **the nodal functional**: it has zero interior coefficients.

On eliminating the physical four, write the remaining matrix as in the linked witness proof with $F$ now having 714 columns. The first two determinants of $W-eI$ are positive by exact rational arithmetic. The lower and upper test matrices are $S(\mp e I)$ by order reversal of the inverse. The same [integer spectral enclosure](R634-the-common-inertia-of-both-complete-terminal-forms.md) applies with $N=714$: $714\cdot 2^{48}<2^{58}$, and digit recombination uses arbitrary precision. Divide each of the two displayed corners by 2 before the fixed point test; the largest absolute entry of either scaled matrix is below 32. The old conversion bound remains covered by $130N$ integer units, including subnormal errors. The first certified positive value for the lower test and last certified negative value for the upper test are respectively bounded by
$$
 2(15048156183655-1174734)/2^{55},\qquad
 2(-15752060928239+1148500)/2^{55}.
$$
The common spaces are given by the corresponding halves of the two orthogonal polar factors. These bounds imply all claims by min-max. A symmetric lower comparison with that many positive directions also gives at least that many for anything above it. The negative count need not survive that last step.

[Run 48582156639](https://github.com/Rogerhu12/math-research-public/actions/runs/48582156639) used [the independent workflow](../../../.github/workflows/exact-nearby-e68-r634-independent-terminal-directions.yml), side −1, side +1, then join, with the original five pieces and no center matrix. The side ZIPs 16423286804 and 16422331904 have SHA-256 6ef243b757e7042a7c046a49476e5a3552404e4c94859ffed720e9887b3a5ae9 and a88405c5ad78c23f4f6bd420116401994f056fd4678e26bd4d390be9e166ac11.
The joint ZIP 16422781960 has SHA-256 f62f8fc722f8c8705073990e3aeed33c666764f9e181030009f0a582ba610fc8. The true interior read on each root cell, the continuous complementary energy, and recovery through both arms of the full shooting equation remain separate. This is not a subtraction of 357 from the remaining 33296.
