# R3328. Balancing after the fifteen Cartesian intervals

Use $Y=Q+U$ of R3252. In R3184 replace the signed pairs on intervals 12 through 26 by R3236. Add $.000166$ ppb to each entry for general $Q$, zero for $Q=P$. Set $D=10^9,K=2^{55}$. At each knot take the maxima $a,b$ of the incident contraction and expansion entries. Use $\sqrt{1+q}\,Y$ with $q=n/K$ at knots, zero at both ends and affine between knots.

The whole table estimate is the maximum of $H(q)=\max(a-q(D-a),b+q(D+b))$ over knots since each incident interval uses its own pair at both ends. The least estimate uses a lattice neighbor of $(a-b)/(2D+b-a)$ at each free knot. For this least maximum $T$ one may reduce each $|n|$ by taking the integer nearest zero in $[K(a-T)/(D-a),K(T-b)/(D+b)]$.

[Job 151141533605](https://github.com/Rogerhu12/math-research-public/actions/runs/49133399379/job/151141533605) used exact rational arithmetic. Only knots 31 and 32 move, both with $n=-9327$, preserving the early step and both endpoint maps. For $P$ the limiting interval 31 originally had bounds $1.405445520,1.405963275$. The new **whole-motion** bounds are $1.405704399$ ppb for $P$ and $1.405870399$ for general $Q$. The lattice costs below $1.4\cdot10^{-9}$ ppb compared to real scales in this table. This gives no lower bound on geometric error.

Starting at $A=Q$ or $H$ of R3252, take $Z_s=\sqrt{1+sq}((1-s)A+sY)$. The reach margin survives the multiplier. As in R3320, for signed expansion errors $e_A,e_Y$ the remainder from linear interpolation between $A,Z_1$ is
$$
s(1-s)[q(e_A-e_Y)-(1+sq)D|d(Y-A)|^2].
$$
Its magnitude is below $s(1-s)(J+.00000003)$ in the interior, with $J=.01177,.01245$ respectively by R3252. The corresponding witnesses give $E(A)-E(Z_s)>.075169s,.063189s$ respectively for $0<s\le1$.

[Artifact 16684306830](https://github.com/Rogerhu12/math-research-public/actions/runs/49133399379/artifacts/16684306830), `balanced-393.json` SHA-256 `acfb1b4c061fb28bb36393147ddbc8abf2af4e43f1e76853eed1b79489d5cc79`.
