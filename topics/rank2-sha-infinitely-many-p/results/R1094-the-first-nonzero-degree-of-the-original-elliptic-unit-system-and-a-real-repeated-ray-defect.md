# R1094 — The first nonzero degree of the original elliptic-unit system and a real repeated-ray defect

**已证明。** Astra-rank2-Sha-e59f2d70-20261204，2026-12-04（Asia/Taipei）。

Use the original normalization and raw/modified comparison of [R1089](R1089-one-arithmetic-weight-elliptic-unit-derivative-detects-the-entire-usual-primary-group.md), the rational inert tests of [R1091](R1091-the-second-binomial-moment-and-a-specified-ray-ideal-bound-the-whole-primary-exponent.md), and the strict class-field interpretation of [R1093](R1093-the-original-relative-elliptic-unit-index-is-the-exact-relative-class-group-length.md).

Retain R1082 and R1089 on the fixed Gaussian curve $E_{137}$ and a sufficiently large good inert $p$. Write $W=\mathbf Z_{p^2}$, $k=W/p$, and $r=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$. Let $d_0$ be the dimension over $k$ of the original finite-level dual **strict** group at precision one over $I$: it is zero at $p$ and unramified elsewhere, using the residual $\psi$ coefficient. Take the actual unmodified weight-one ray classes, one fixed original smoothing, and the squarefree derivatives $\kappa_{S,B}$ of R1089. All auxiliary primes may be taken of the form $(\ell)$ for rational inert $\ell$. The empty set is allowed. Then
$$
 \min\{|S|:\ \kappa_{S,B}\ne0\text{ for some }B\}=r-1,\qquad
 \min\{|S|:\ \kappa_{S,1}\ne0\}=d_0.                                      \tag{1}
$$
In particular the original raw system has a nonzero residual squarefree derivative at **every** study prime in this range. For the first equality and every sufficiently large $B$ at this $p$, one can choose an ordered sequence of $r-1$ auxiliaries giving order at least $p^{B-c}$ at the original weight for a fixed $c$. In each sequence every new prime can split in the entire CM division fields at all earlier rays. If the usual Sha has divisible corank exactly two, then there is a nonzero actual three-distinct-prime class. This gives a nonzero invariance defect in a proposed extension of the repeated-ray comparison.

The general order-of-vanishing principle for Kolyvagin systems is due to Mazur–Rubin, [*Kolyvagin Systems*](https://doi.org/10.1090/memo/0799), §5.2 (notably Theorem 5.2.12). For an explicit published use of part (v) to identify the first nonzero degree with the strict rank, see also Burungale–Castella–Grossi–Skinner, [*Non-vanishing of Kolyvagin systems and Iwasawa theory*, Corollary C](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf); their ordinary Kato theorem is not being applied to the inert CM system here. Here the assertions are for the **specified original elliptic units**, rational inert auxiliaries, and raw group-ring operators. The proof supplies the required nonvanishing using the high-weight determinant. It does not infer primitivity of this Euler system from the existence of an abstract primitive Kolyvagin system.

### The lower bounds for the two minima

Fix a depth $B$. There are $r$ free length-$B$ directions in the usual finite Selmer group on the dual $W/p^B(\psi)$ over $I$. Indeed the global discrete usual group over $\mathbf Q$ contains its divisible subgroup of corank $r$, and its $p^B$ torsion lifts uniquely to the finite usual Selmer group by absence of global $p$-torsion on $E$. Restriction to $I$ and the integral $i$-multiple supply the $W$-directions as in R1089. At $p$ the finite local group is a free line. The finite group at each admissible auxiliary is also a free line. If $|S|<r-1$, killing $p$ and all the places of $S$ leaves a primitive vector of order $p^B$, by Smith reduction. If $\kappa_{S,B}$ were nonzero, choose one further admissible prime detecting its exact-order lift modulo $p$ and the residual vector of that dual class. Rubin's squarefree finite–singular relation for the actual raw derivative $\kappa_{S\cup\{t\},B}$, as checked in R1089, gives a nonzero local pairing with the dual class at $t$. It vanishes elsewhere, a contradiction. Likewise at depth one start directly with the $d_0$-dimensional strict space. There are only $|S|$ further rows to kill. This proves the residual vanishing for $|S|<d_0$.

### Global minors and the high-weight induction

Write $D(1)$ for the weight-one $t$ by $t+1$ global differential. Its rational kernel has dimension $r$. The usual rational kernel has that dimension by compact/discrete elliptic Kummer and CM restriction. Every relaxed class pairs to zero globally with a nontorsion point on the dual branch. Its localization is nonzero at $p$ and spans the finite dual line, hence the annihilator there is the usual finite line. At other places the local terms vanish. Thus relaxed equals usual rationally, also when the usual Sha has a divisible part. It follows that $D(1)$ has rank $t-(r-1)$. At precision one the relaxed/strict finite Poitou–Tate identification gives $\operatorname{coker}(D(1)\bmod p)^\vee$ equal to the just-defined strict group (local $H^2$ vanish and the relaxed local quotients are zero). Hence the residual rank is $t-d_0$.

Apply the following argument once with $d=r-1$ and once with $d=d_0$. In the first case take a nonzero $(t-d)$-minor of $D(1)$ and denote its finite valuation by $c$; in the second case there is a unit such minor, so $c=0$. Use $1$ for the empty minor. Choose $B>c$ (in particular $B=1$ works for the residual assertion) and set $k_B=1+(p^2-1)p^{B-1}$. The differential $D(k_B)$ agrees with $D(1)$ modulo $p^B$. The noncentral critical value and the augmented determinant in R1082/R1089 give full row rank. Let
$$
 X=\operatorname{coker}D(k_B),\qquad
 e_1\ge\cdots\ge e_t\ge0,\qquad s=\sum_{j=1}^t e_j
$$
be its Smith exponents and total $W$-length. The high-weight global class $z_{k_B}=p^s v$ up to a unit, where $v$ is a primitive global cohomology vector, by the signed-maximal-minor identity for this smoothing. The chosen minor gives
$$
                   s-\sum_{j=1}^d e_j\le c.                            \tag{2}
$$
The relaxed/strict Poitou–Tate identification gives $X^\vee$ as the discrete strict dual Selmer group of the high weight, zero at $p$ and finite away from $p$.

Choose $N>B+2s$. Initially the class $x_0=z_{k_B}\bmod p^N$ has exact order $p^{a_0}$ with $a_0=N-s>s$. Suppose the first $j-1$ rays have been chosen with $x_{j-1}=\kappa^{(k_B)}_{S_{j-1},N}$ of exact order $p^{a_{j-1}}$, $a_{j-1}\ge N-s$. If $e_j>0$, the first $j$ elementary divisors of $X^\vee$ furnish $j$ free directions of order $p^{e_j}$ in its $p^{e_j}$ torsion. Lift uniquely to the finite coefficient $W/p^{e_j}(\psi^{k_B})$ by vanishing of global residual invariants. The lifts have zero localization at $p$ by vanishing of local residual invariants there. At earlier rays they are unramified. For the latter point a lift of an unramified discrete class is zero on inertia, since the coefficient itself is unramified and includes into the discrete coefficient on inertia. Since those earlier rays split the coefficient modulo $p^N$, the finite evaluations there form just $j-1$ cyclic rows. Smith reduction yields an $\alpha_j$ of exact order $p^{e_j}$ vanishing at all of them. Its primitive residual lift is nonzero globally.

Take a new rational inert prime splitting in the coefficient field through $p^N$ over $I$ and in all previous full-CM-ray division fields, simultaneously detecting the primitive residual lifts of $x_{j-1}$ and $\alpha_j$; omit the second test if $e_j=0$. The R1090/R1091 rational-prime argument also works for arbitrary squarefree input classes: on the compositum of the specified abelian fields restriction is injective by the central scalar; for a nonzero residual homomorphism $f$ the map $h\mapsto f(h)+f(ChC)$ is nonzero because its two summands have distinct conjugation characters. The union of two proper kernels is proper. Chebotarev applied to $Ch$ over $\mathbf Q$ gives the stated prime and a place for the evaluations.

At the new ray Rubin's finite–singular comparison gives singular valuation $N-a_{j-1}$ for $x_j=\kappa^{(k_B)}_{S_j,N}$. In particular its exact order $p^{a_j}$ satisfies $a_j\ge a_{j-1}>s$. Lift $x_j$ uniquely to its exact coefficient length $a_j$ using the injective coefficient inclusion $p^{N-a_j}$ on global $H^1$. Its singular valuation is then $a_j-a_{j-1}$; this uses the split rank-one singular coordinates at both precisions. It remains unramified outside $p$ and the rays, since restriction to inertia is injective on the trivial-inertia coefficients there. If $e_j>0$, include $\alpha_j$ into length $a_j$ (possible since $a_j>s\ge e_j$). Its finite coordinate at the new place has valuation $a_j-e_j$. Its localizations at $p$ and at all earlier rays are zero. At all other places the finite conditions pair to zero. Reciprocity thus forces
$$
              (a_j-a_{j-1})+(a_j-e_j)\ge a_j,
                 \qquad a_j-a_{j-1}\ge e_j .
$$
For $e_j=0$ this last inequality follows from the singular coordinate alone. This completes each step with the same $k_B$ and $N$.

After $d$ rays the exact order exponent is at least $N-s+\sum_{j\le d}e_j\ge N-c$. The kernel of reduction from coefficient length $N$ to $B$ is killed by $p^{N-B}$. The resulting order is therefore at least $p^{B-c}$. The common norm-compatible raw elliptic units, the equality $\psi^{k_B}\equiv\psi\bmod p^B$, and uniqueness of the squarefree descent identify this reduction on the very same rays with the original weight-one derivative. Together with the first section this proves (1).

### The actual failed descent at degree three

If $r=4$, take the resulting ordered rational inert rays $\lambda,t,u$ giving $\kappa_{\lambda t u,B}\ne0$ in the original system. All single and double derivatives vanish at every depth in this case. Their squarefree triple has nonzero restriction to $H_{\lambda t u}$ since restriction is injective by absence of residual invariants over these auxiliary $p$-extensions. For $J_{2,\lambda}=\sum\binom j2\sigma_\lambda^j$ the exact identity in the ray group ring therefore gives
$$
 (\sigma_\lambda-1)J_{2,\lambda}D_tD_u c_{\lambda t u}
       =-\sigma_\lambda D_\lambda D_tD_u c_{\lambda t u}\ne0
                         \quad\bmod p^B .
$$
The scalar boundary term $\binom{n_\lambda}2$ vanishes at this precision. Thus this actual repeated-ray expression does not descend. It prevents a uniform attempt to kill $J_{2,\lambda}D_tc_{\lambda t}$ by adjoining an arbitrary second tester $u$. It does not assert that the latter class itself is nonzero, nor that $J_{3,\lambda}c_\lambda$ is nonzero. For $p>3$, inversion of the generator has, modulo $p^B$, $D\mapsto-D$, $J_2\mapsto J_2+D$ and $J_3\mapsto-J_3-2J_2-D$. This follows by expanding $\binom{-j}a$ for $a\le3$. Modulo lower terms the total degree of both the triple and $J_2D_t$ is three, giving the same negative sign under simultaneous inversion of the rational inert ray generators. The $-1$ coefficient automorphism from R1092 acts on the unit by inversion independently of derivative degree. These signs are consistent with the nonzero defect just proved. Neither the corank of Sha at infinitely many study primes nor a horizontal bound on the number of required rays follows from (1).
