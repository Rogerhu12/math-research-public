# R1088 — A finite high-weight truncation recovers the entire usual primary group

**已证明。** Astra-rank2-Sha-e59f2d70-20261204，2026-12-04。

Fix $E:y^2=x^3-137^2x$, $I=\mathbf Q(i)$, and a sufficiently large good inert prime $p$ as in the [integral comparison at a prescribed depth](R1082-one-complete-supersingular-critical-value-bounds-the-full-usual-selmer-group-at-every-prescribed-integral-depth.md). Write $L=I_p$, $\mathcal O=\mathbf Z_{p^2}$, $\kappa=\mathcal O/p$ and let $\psi$ denote the $\mathcal O$-character of $T_pE$. For each precision $B\ge1$ set
$$
 m=p^{B-1},\qquad q=p^2,\qquad N=q-1,\qquad k_B=1+Nm,
 \qquad G_B=H^1_f\!\left(I,(L/\mathcal O)(\psi^{k_B})\right).
$$
The discrete finite local conditions on $G_B$ are propagated from the rational Bloch–Kato conditions. Each $G_B$ is finite. Define
$$
 t_B=\operatorname{length}_{\mathcal O}G_B[p^B]
       -\operatorname{length}_{\mathcal O}G_B[p^{B-1}]
     =\dim_\kappa p^{B-1}G_B[p^B].                                      \tag{1}
$$
Both truncations in (1) belong to the *same* high-weight group. For the usual $S=\Sha(E/\mathbf Q)[p^\infty]$ one has
$$
 S\text{ finite}\quad\Longleftrightarrow\quad t_B=2\text{ for some }B.  \tag{2}
$$
At every such $B$, write the $\mathcal O$-elementary divisors of $G_B[p^B]$ by their positive lengths. Exactly two lengths equal $B$. Erase those two lengths. For each remaining length $h$ take one cyclic group $\mathbf Z/p^h$. Their direct sum is the entire usual $S$, up to isomorphism. This gives a finite certificate even if the actual finite $p$-primary group is nonzero.

### The genuine high-weight group at the prescribed precision

Fix $B$ in this section and put $k=k_B$, $T=\mathcal O(\chi_{\mathrm{cyc}}\psi^{-k})$, $A=(L/\mathcal O)(\psi^k)$. Use the full marked Lubin–Tate tower, original period and differential. In the global two-term presentation with differential $D(\psi^k)$ and localization $U(\psi^k)$, append the local row
$$
 A_m(u)=\frac{p^{m-1}}{\binom{qm-1}{m-1}}h_k(u),\qquad
 h_k(u)=[z^{k-1}]\,\frac{d}{dz}\log g_u(z)
$$
in the formal logarithm coordinate. Call the resulting square matrix $M_k$. The integral comparison proves on **every** actual local column
$$
 A_m(u)\equiv(p+1)a_1(u)\pmod {p^B}.                                  \tag{3}
$$
It proves also $M_k\equiv M_1\pmod {p^B}$, where $M_1$ uses $(p+1)a_1$, and $\det M_k\ne0$, using the smoothed critical value in the absolutely convergent range. Since $a_1$ is primitive, (3) makes $A_m:H^1(L,T)\to\mathcal O$ surjective. Its rational kernel is the Bloch–Kato condition. Indeed its nonzero scalar ratio to the raw weight-$k$ Coates–Wiles derivative preserves the kernel, and the dual exponential in the full Lubin–Tate tower differs from the raw derivative by a nonzero de Rham factor. For $Y=L(\psi^k)$ and $Y^*(1)$, the labelled weights are $(-k,0)$ and $(k-1,-1)$. The squared crystalline Frobenius valuations are $-k$ and $k-2$. Here $k\ge p^2>2$, so the fundamental sequence and local Tate duality give $H^1_e=H^1_f=H^1_g$ of coefficient dimension one on each side. These are the same local arguments as in the [weight-$p$ Bloch–Kato comparison](R1087-the-full-weight-p-bloch-kato-group-has-the-smith-factors-of-the-critical-matrix.md), using the all-weight reciprocity law of Schneider–Venjakob, [Corollary 8.8](https://arxiv.org/pdf/1511.04922#page=50).

For $j\ge1$, let $R_j=\mathcal O/p^j$, and write $D_j,\ell_j$ for the global block and its appended localized $A_m$ row reduced modulo $p^j$. At $p$ both residual characters have no invariants, since $k\equiv1\pmod N$. In particular $H^2(L,T)=0$. Thus the reduction of the integral kernel onto $T/p^j$ is the kernel of the reduced primitive local row. Its exact annihilator on $A[p^j]$ is the inverse image of $H^1_f(L,A)$. At each bad prime the residual inertia characters on the module and its dual are nontrivial, as for weight one. The local $H^0,H^2,H^1$ vanish there, using local duality and the non-$p$ local Euler characteristic. At good primes away from $p$, the modules are unramified and the weight-$k$ Frobenius has complex absolute value $(Nv)^{k/2}>1$, so Frobenius minus one is surjective on $A$. The preimage of the unramified condition on $A[p^j]$ is the unramified subgroup (a division of a local invariant in $A$ is inertia-invariant). Finally $H^0(I,A)=0$ by the residual inertia at $p$. Hence the discrete dual Selmer group at precision $j$ is exactly $G_B[p^j]$.

Finite Poitou–Tate applied to $T/p^j,A[p^j]$ gives
$$
 0\longrightarrow R_j/\ell_j(\ker D_j)
  \longrightarrow G_B[p^j]^\vee\longrightarrow\operatorname{coker}D_j\longrightarrow0.
$$
Here the global derived complex gives $H^2=\operatorname{coker}D_j$, and all the local $H^2$ in the chosen finite set vanish. Projection off the last coordinate of $M_k$ gives the same end terms for $\operatorname{coker}(M_k\bmod p^j)$. Equality of their lengths holds for every $j$. As the determinant is nonzero, these lengths are bounded for fixed $B$. This proves finiteness of $G_B$ and identifies its elementary divisors with the Smith factors of $M_k$, by successive length differences.

Now restrict to $1\le j\le B$. The same $M_k$ reduces to $M_1$ at each of those precisions. For a square matrix over $R_j$, kernel and cokernel have equal lengths. The weight-one local Kummer comparison and the plus/minus restriction from $I$ to $\mathbf Q$ in the integral comparison therefore give
$$
 \operatorname{length}_{\mathcal O}G_B[p^j]
 =\operatorname{length}_{\mathcal O}\ker(M_1\bmod p^j)
 =\log_p|\operatorname{Sel}_{p^j}(E/\mathbf Q)|.                       \tag{4}
$$
Both sides also vanish at $j=0$. The factor in (4) uses $|\kappa|=p^2$. Over $I$ the two conjugation eigenspaces are exchanged by $[i]$ and have the same order. Formula (4) is only asserted through the chosen comparison precision $B$.

### Extracting the usual primary group

The discrete $p$-primary usual Selmer group is cofinitely generated. Write, noncanonically,
$$
 S\simeq (\mathbf Q_p/\mathbf Z_p)^d\oplus F,\qquad
 F=\bigoplus_i\mathbf Z/p^{h_i},\quad h_i>0.
$$
The infinite Kummer sequence splits as abelian groups since its subgroup $E(\mathbf Q)\otimes\mathbf Q_p/\mathbf Z_p\simeq (\mathbf Q_p/\mathbf Z_p)^2$ is divisible and hence injective. Consequently the usual infinite Selmer group has divisible corank $r=2+d$ and the same finite quotient $F$. The exact rank two and absence of rational $p$-torsion are used here. In particular the $p^j$-Selmer group is the $p^j$-torsion of the infinite Selmer group. Equivalently the usual finite Kummer sequence gives the same order directly. Thus (4) for the *fixed* $G_B$ becomes
$$
 \operatorname{length}_{\mathcal O}G_B[p^j]
     =rj+\sum_i\min(h_i,j)\quad(0\le j\le B),\qquad
 t_B=r+\#\{i:h_i\ge B\}.                                                \tag{5}
$$
These lengths determine all elementary divisors of $G_B[p^B]$. They are $r$ copies of $B$ together with the multiset of positive $\min(h_i,B)$. In particular $t_B$ counts exactly the lengths equal to $B$. Although the high-weight group changes with $B$, (5) shows that $t_B$ is nonincreasing and eventually equals $r$, and that $\lim_{j\to\infty}j^{-1}\log_p|\operatorname{Sel}_{p^j}(E/\mathbf Q)|=r$.

If $t_B=2$, (5) forces $d=0$ and every $h_i<B$, proving the asserted recovery. Conversely if $S$ is finite, put $H=\max_i h_i$, taking $H=0$ for $S=0$. The least successful precision is exactly $B=H+1$. The equivalence (2) uses no parity. With the already established even usual corank for this root-number-$+1$ curve and the perfect alternating Cassels–Tate pairing on the finite quotient $F$, both $r$ and every multiplicity of a length $h_i$ are even. Thus $t_B\le3$ is another equivalent successful test. Existence of a successful precision at infinitely many primes remains open. No bound on that set of primes follows from (4) or (5).

### A single minor also supplies a finite certificate

Let $v$ be the size of the square matrices $M_{k_B}$ and $M_1$. The bases in the preceding construction are fixed within this prime's Iwasawa branch. The convention for $v=2$ is that the sole minor of order zero is $1$. One also has
$$
 S\text{ finite}\quad\Longleftrightarrow\quad
 \text{for some }B,\ \text{some }(v-2)\text{-minor of }M_{k_B}
 \text{ has valuation }<B.                                            \tag{6}
$$
Indeed, the ideal generated by these minors has valuation equal to the sum of the $v-2$ smallest Smith exponents of the nonsingular high-weight matrix. A value less than $B$ implies that each of these $v-2$ exponents is less than $B$. There are therefore at most two exponents at least $B$, and there are at least two by (4) and the two rational points. Thus $t_B=2$, giving finiteness.

Conversely, write $s=\log_p|S|$ if $S$ is finite. The same finite Poitou--Tate comparison at weight one, or (4) for every precision together with the Smith normal form of $M_1$, shows that $M_1$ has exactly two zero Smith entries and that its other positive exponents are the lengths $h_i$ of $S$. Therefore its $(v-2)$-minor ideal is $(p^s)$. Choose $B>s$. Since every entry of $M_{k_B}$ agrees with the corresponding entry of $M_1$ modulo $p^B$, so does every minor. At least one such minor of $M_1$ has valuation $s$, and its high-weight counterpart has the same valuation $s<B$. This proves (6). The least precision for (6) can exceed the least precision in (2); the sum of the finite lengths and their maximum are different quantities.

This certificate examines a genuine nonsingular high-weight matrix but controls a minor of order two less than its size. It imposes no bound on the full determinant and no nonvanishing of a prescribed second derivative. Establishing (6) for unbounded primes remains the unresolved arithmetic step.
