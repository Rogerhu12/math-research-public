# The fixed two-row ideal at the single level 59

Status: exact finite-level calculation. At $p=59$ the first specified Cartan row is a unit at every allowed coefficient place. The calculation gives no bound for variable $p$.

Use the labels in [the Pries–Ulmer coordinates](2026-12-09-exact-pries-ulmer-coordinates-for-the-two-fixed-cartan-rows.md), §6a. Take $D=2$, $k=(p+1)/6=10$, $a=2$, and $c=-s/2=1$. The trace subsets are the $0,a,-a$ fibers of the Dickson polynomial $D_{10}(X,2)$ modulo $59$. Here $a^2=3D^{10}\bmod59$. This polynomial is even. The representatives $1\le r\le29$ of the root pairs $\{r,-r\}$ are as follows.

| Fiber | Representatives |
| --- | --- |
| $0$ | $2,4,13,20,27$ |
| $2$ | $8,9,12,14,19$ |
| $-2$ | $1,10,11,15,24$ |

Put $\xi=\zeta_{59}$, $u_r=\xi^r+\xi^{-r}$ and $R=\mathbf Z[\xi+\xi^{-1}]$, the ring of integers of the maximal real subfield. In each row $E_j$ is the sum of the five indicated $u_r$. Set
$$
B=2E_0-E_1-E_2,\qquad G=E_1-E_2.
$$
Then
$$
 N_{R/\mathbf Z}(B)=-603628885648057494581,\quad
 N_{R/\mathbf Z}(G)=714924299=59^5.
$$
The index of $(B,G)$ is also $59^5$, with additive quotient $(\mathbf Z/59)^5$. In particular $(B,G)=(G)$, since $(G)\subseteq(B,G)$ and the indices are equal. The single prime over $59$ in $R$ has norm $59$, so $(G)$ is its fifth power. Thus $G$ alone is a unit at every prime outside $59$. The original first row differs from $C=(\zeta_3-\zeta_3^2)G$ by units at every prescribed place $q\ge117$, $q\equiv\pm1\bmod59$.

For verification use $1,u_1,\ldots,u_{28}$ as the integral basis. It is related to the power basis by a unit triangular integral matrix, because $u_r=D_r(u_1,1)$ is monic of degree $r$ for $r\ge1$. Use $u_0=2$, $u_{29}=-1-\sum_{r=1}^{28}u_r$, and $u_ru_j=u_{r+j}+u_{r-j}$. The resulting $29\times29$ multiplication matrices have the displayed determinants. The combined $29\times58$ matrix generates $(B,G)$. Its column Hermite normal form $H$ has determinant $59^5$ and $59H^{-1}$ has integral entries, yielding the claimed Smith invariants. The gcd of the two determinants supplies a certified multiple of the Hermite index for modular HNF.

All nonzero frequencies are Galois conjugate. A change $\beta\mapsto d\beta$ with $d\in\mathbf F_{59}^\times$ multiplies the traces by $d$ and the sign $h$ by the quadratic character of $d$. When this sign reverses the two halves, inversion on the torsor preserves the trace and interchanges the two nontrivial cubic labels. It follows that $G$ changes by a Galois automorphism and possibly a sign. All choices of $\beta$, cubic labeling, and nonzero frequency at this one level satisfy the same conclusion.

Reproduction: local run `g12-p59-hnf-1`, Python 3.12.16 and SymPy 1.14.0, `python scripts/p59_fixed_dickson_ideal.py` from the topic directory. The script fixes exactly the parameters above. Its SHA-256 is `db641c40e33824dc03cd11d5167887da8c4cea9b2c863188537e88452058f487`. UTF-8 standard output with LF line endings and a final newline has SHA-256 `b877e3b1cc22dc40bb57f46a1bf748ce20e8caa75e423ebd28ce59d869f4efca`.
