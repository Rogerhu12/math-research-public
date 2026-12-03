# R1091 — The second binomial moment and a specified division-field ray class bound the whole primary exponent

**已证明。** Astra-rank2-Sha-e59f2d70-20261204，2026-12-04（Asia/Taipei）。

Use the actual units, exclusions and coefficient conventions of [R1089](R1089-one-arithmetic-weight-elliptic-unit-derivative-detects-the-entire-usual-primary-group.md) and [R1090](R1090-one-composite-division-fiber-class-and-two-explicit-integers-detect-the-original-primary-groups.md). Keep the fixed Gaussian curve $E=E_{137}$, the full-conductor arithmetic weight-one elliptic-unit system and sufficiently large good $p\ge5$ of the one-prime comparison. At a split $p$ take either coefficient component. Write $M=p^B$, $\lambda=(\ell)$ for an admissible rational inert auxiliary prime, $H_r$ for the product of the cyclic $p$-ray fields at the displayed squarefree conductor, and $c_r$ for the raw specialized Euler class over $H_r$ reduced modulo $M$. If $n_\lambda=p^{v_p(\ell+1)}$ and $\sigma_\lambda$ generates its cyclic group, put
$$
D_\lambda=\sum_{j=0}^{n_\lambda-1}j\sigma_\lambda^j,\qquad
J_\lambda=\sum_{j=0}^{n_\lambda-1}\binom j2\sigma_\lambda^j.
$$
If the raw $J_\lambda c_\lambda$ has order $p^b>1$ **over $H_\lambda$**, then
$$
          p^{B-\lceil b/2\rceil}\Sha(E/\mathbf Q)[p^\infty]=0. \tag{1}
$$
One does not assume that the unscaled second moment descends. If the usual primary group is infinite, this moment vanishes at every finite coefficient depth.

### Squarefree classes and scaling

Suppose $\Sha[p^\infty]$ has an element of order $p^d$, $1\le d\le B$. The usual finite Selmer group has four free directions of length $d$. Indeed the divisible corank is even by the established $p$-parity theorem and rank two, and a nonzero finite primary quotient has paired elementary divisors by Cassels–Tate. Consequently the primary group supplies at least two free directions of that length, in addition to the two Mordell–Weil directions. For the parity input use T. and V. Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Annals of Mathematics 172 (2010), [Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf); the root number of this fixed curve is +1, as in R1086. For the alternating pairing with exactly divisible kernel use Milne, *Arithmetic Duality Theorems*, I §6; its unconditional elliptic-curve statement is also recorded in his [Arithmetic Duality, §3, pp. 7–8](https://www.jmilne.org/math/xnotes/Tate100.pdf). A finite abelian p-group with a perfect alternating pairing has paired elementary divisors: pair an element of largest order with another having a pairing of that order, split their nonsingular two-generator plane, and continue on its orthogonal complement. The finite Kummer sequence splits over their free cyclic summands. Restriction and the CM decomposition give four free directions over the length-$d$ coefficient ring on the dual character over $I$.

Every one- or two-distinct-prime squarefree Kolyvagin derivative at precision $M$ has order at most $p^{B-d}$. For two factors $\lambda_1,\lambda_2$, take a primitive dual class of order $p^d$ vanishing at $p,\lambda_1,\lambda_2$ by Smith reduction of three local rows on the four directions. The Kummer conditions above $p$ have total rank one on this branch, including the split case. If the derivative has order $p^e$ with $e>B-d$, simultaneously detect its primitive residual lift and that of the dual class at a third admissible prime $u$. Rubin's squarefree finite–singular comparison gives the singular coordinate of $\kappa_{\lambda_1\lambda_2u,B}$ there with valuation $B-e$. Its pairing with the dual class included at precision $B$ has valuation $(B-e)+(B-d)<B$, and all other local terms vanish. This contradicts global reciprocity. For a single factor use two local rows and one fewer auxiliary prime. Simultaneous residual detection needs only the union-of-two-proper-subgroups argument on the split-coefficient field.

Set $\delta=B-d$ and write $\widetilde c=p^\delta c$ for the scaled system. All its one- and two-distinct-prime squarefree derivatives vanish globally. The identity
$$
       (\sigma_\lambda-1)J_\lambda=\binom{n_\lambda}2-\sigma_\lambda D_\lambda
$$
shows that $J_\lambda\widetilde c_\lambda$ descends to $I$. For a terminal prime $t$ splitting in the full coefficient and $\lambda$-division fields, $J_\lambda D_t\widetilde c_{\lambda t}$ also descends: the $\lambda$-difference is killed by the vanishing of the scaled two-prime derivative, while the $t$-difference is killed by $(\sigma_t-1)D_t=n_t-N_t$ and the Euler norm to $H_\lambda$, whose Euler factor vanishes modulo $M$ when $t$ splits. Both descents are unique since residual invariants vanish in the auxiliary $p$-extensions. At good places away from $p$ and the ramified ray primes, the classes are unramified by restriction to inertia, unchanged under the auxiliary unramified extensions there. At the bad places the local cohomology vanishes.

### Finite–singular comparison with a repeated binomial weight

Choose the terminal prime $t=(t_0)$ rational inert and splitting in $\Omega'=I(E[p^B],E[\ell])$. The two simultaneous residual tests still work. Restriction to $G_{\Omega'}$ gives nonzero additive homomorphisms $w$ by the abelian central scalar. For each such $w$ on a CM character branch, $h\mapsto w(h)+w(ChC)$ is nonzero, where $C$ is complex conjugation. Its two summands transform under conjugation by $g\in G_I$ by $\bar\rho(g)$ and $\bar\rho(CgC)$, distinct characters (the two conjugate fundamental characters at inert $p$, or different Cartan factors at split $p$). They cannot cancel identically. Pick $h$ off both kernels, apply Chebotarev over $\mathbf Q$ to $Ch$ in the common finite Galois closure, and take a prime above $t_0$ giving this Frobenius. Its square gives the required simultaneous evaluations over $I$; the prime splits there in $\Omega'$ and can avoid all fixed conductors.

The last comparison follows directly from the original algebraic units. Take $\mathfrak p=(p)$ at inert $p$ and the chosen $\mathfrak p\mid p$ in the split case. Put $\Omega=I(E[\mathfrak p^B\lambda])$, $q=t_0^2$ and $n=p^{v_p(q-1)}$. This $\Omega$ trivializes the inverse-character twisting vector $e^\vee$; the remaining Kummer coefficient is $\mu_M$. Let $F$ be the fixed full-conductor translated elliptic function, let $u_0=F(\xi(\Omega_{\mathbf C}/\psi(\mathfrak p^B\lambda)))\in\Omega^\times$ be the lower primitive unit, and let $u$ be the norm from $\Omega I(E[t])$ to $\Omega H_t$ of its primitive upper counterpart at $\mathfrak p^B\lambda t$. The genuine Euler norm gives $N_{\Omega H_t/\Omega}u=1$ since $t$ splits in $\Omega$. Reduction at every prime over $t$ gives $\bar u=\bar u_0^{(q-1)/n}$. Indeed the $t$-division points reduce to zero by good supersingularity, the complementary division coordinate is unchanged since $\psi(t)=-t_0$ acts trivially on $E[\mathfrak p^B\lambda]$, and the norm contains $(q-1)/n$ conjugates. The same reduction holds for every conjugate, choosing lifts of $\operatorname{Gal}(\Omega/I)$ that act trivially on the independent $H_t$.

Take $v\in(\Omega H_t)^\times$ with $\sigma_t v/v=u$ by Hilbert 90. Then $D_tu=v^n/Nv$. Over $H_\lambda$ the unique descent of $D_tc_{\lambda t}$ is
$$
    \operatorname{cor}_{\Omega/H_\lambda}
           \bigl(\delta_M((Nv)^{-1})\otimes e^\vee\bigr). \tag{2}
$$
Indeed $\Omega$ and $H_t$ are disjoint over $I$ by the full CM division image. Restricting (2) to $H_\lambda H_t$, the base change formula for corestriction and $M\mid n$ give precisely $D_t c_{\lambda t}$. Another choice of $v$ changes $Nv$ by an $n$-th power.

Fix a place over $t$. For a uniformizer $\varpi$ in the totally tamely ramified local extension of degree $n$, $\zeta=\overline{\sigma_t\varpi/\varpi}$ is a primitive $n$-th root of unity. For every conjugate $g$ the two local coordinates are related by
$$
 (\overline{g u_0})^{(q-1)/M}
     =(\overline{g u})^{n/M}
     =(\zeta^{n/M})^{v_{\Omega H_t}(gv)}.
$$
The left side is the finite Frobenius evaluation of Kummer of $g u_0$. The singular coordinate of Kummer of $(gNv)^{-1}$ is minus the same valuation in its uniformizer basis, since the residue degree for that local norm is one. Thus they correspond up to a unit independent of $g$. At the split place the restriction of (2) is the sum over conjugates, with identical coefficient twisting vectors on the two sides. Hence we may sum these identities with any integral weights on $\operatorname{Gal}(H_\lambda/I)$, in particular with $J_\lambda$. Scaling by $p^\delta$ yields
$$
  \mathrm{sing}_t(J_\lambda D_t\widetilde c_{\lambda t})
       =\text{unit}\cdot\mathrm{fin}_t(J_\lambda\widetilde c_\lambda).
$$
This calculation requires no invariance of a second derivative in the universal Euler-system module. For the standard squarefree comparisons above use Rubin, *Euler Systems*, Theorems 4.5.1 and 4.5.4 as in the one-prime proof. In a convention using modified Euler classes, a pulled-back term missing $\lambda$ is also killed by $J_\lambda$ since $\sum_j\binom j2=\binom{n_\lambda}3\equiv0\bmod M$ for $p\ge5$.

If $J_\lambda\widetilde c_\lambda$ has order $p^e$ with $e>B-d$, choose a primitive dual class of order $p^d$ vanishing at $p,\lambda$, and then choose the terminal $t$ simultaneously detecting this dual class and the descended second moment, as just proved. The single contribution at $t$ again has valuation $(B-e)+(B-d)<B$. This is impossible. Restriction from $I$ to $H_\lambda$ preserves the descended class's order, so $\max(0,b-\delta)\le\delta$. Hence $b\le2(B-d)$. When $b>0$ this excludes order $p^B$ in $\Sha$ and gives (1) at every smaller admissible $d$ as well.

### Two successive differences of the original norm-one units

Use the composite division-fiber construction with exactly the maximal divisor $m$ of $\ell+1$ supported outside the excluded set, as in R1090; in particular $m$ is odd. Let $K=I(E[m])$, $F_0=K H_m$, $V=\ker(N:\mathcal O_{F_0}^\times\to\mathcal O_K^\times)$ and let $A=A_1,A_2$ denote either of its specified algebraic units in $V$. Set $J_m=\sum_{j=0}^{m-1}\binom j2\sigma^j$ and retain the linear derivative $D_m$. If all $p\mid m$ have infinite usual primary group, then $D_mA$ and $J_mA$ are $m$-th powers in $F_0$. For $d=p^B\parallel m$, reindexing by the two coprime residues gives $J_m\bmod d=J_d(\sigma_d)\sum_{g\in\operatorname{Gal}(H_m/H_d)}g$, since $2$ is a unit. The same full division-fiber transfer identifies the restriction of its $d$-component with the raw primary binomial moment. Formula (1) therefore gives vanishing in each component, and the first-order bound does the same for $D_m$. Powers verified in $I(E[m\ell])$ descend to $F_0$ since the complementary degree $(\ell^2-1)/m$ is prime to $m$.

There is an integral equivalence
$$
        D_mA,\ J_mA\in\mathcal O_{F_0}^{\times m}
                \quad\Longleftrightarrow\quad A\in(\sigma-1)^2 V. \tag{3}
$$
Put $\partial W=\sigma W/W$. By the first-order norm-one comparison take $W_1\in V$ with $\partial W_1=A$ and $W_1^m=D_mA$. At one chosen $w\mid\ell$, $A\equiv1$ and hence $W_1\bmod w\in\mu_m$. Multiply by the inverse of its lift in $\mu_m\subset K$ to arrange $W_1\equiv1\bmod w$ without changing its norm, difference or $m$-th power. Then $J_mA=W_1^{\binom m2}/\sigma(D_m W_1)$. The numerator is an $m$-th power, so $D_m W_1$ is an $m$-th power. Apply the first-order norm-one argument to $W_1$: the one place with residue one suffices to kill the two root-of-unity discrepancies. This gives $W_1=\partial W_2$ with $NW_2=1$ and establishes (3) in the forward direction. Conversely use $W_1=\partial W_2$, $NW_1=NW_2=1$, $D_m\partial=m-N$ and the same binomial identity. Thus absence of successful study primes forces two successive integral differences in the norm-one unit lattice on the whole suitable progression. No higher-moment claim is used.


### A ray class in the division field alone

Write $Y=Y_t$, $R=N_{F_0/K}Y$, and $(Y)=\mathfrak b\mathcal O_{F_0}$ for the explicit integral resolvent of the norm-one comparison. We have $Y\equiv m$ at every place above $\ell$, $(R)=\mathfrak b^m$, and $U_1=D_mA=Y^m/R$. Define
$$
      x_\ell=[\mathfrak b/(m)]\ \in \operatorname{Cl}_{\ell}(K)[m].
$$
Here the modulus is $\ell\mathcal O_K$, and $(m)$ denotes the principal ideal. Indeed $\mathfrak b$ and $(m)$ are prime to $\ell$, and the generator $R/m^m$ of their quotient to the $m$-th power is congruent to one at all places over $\ell$. For either coordinate separately, if $p^B\parallel m$ and the $p$-component of $x_\ell$ has order $p^a>1$, then
$$
               p^{B-\lceil a/2\rceil}\Sha(E/\mathbf Q)[p^\infty]=0.       \tag{4}
$$
Thus a prime detected by the specified ray ideal bounds the ordinary primary group at that same prime.

For the proof let $\Sha[p^\infty]$ contain an element of order $p^d$, $1\le d\le B$, put $\delta=B-d$, $P=p^{B-\delta}$, and $q'=m/P$. The first-order and second-order bounds give orders at most $p^\delta,p^{\min(2\delta,B)}$ for $U_1=D_mA,U_2=J_mA$ modulo $p^B$-th powers in $F_0$. The transfer and prime-to-$p$ descent just used give these bounds for the actual units. As $\mu_{p^B}\subset F_0$, this makes $U_1$ a $P$-th power and $U_2$ a $p^{\max(B-2\delta,0)}$-th power. For example if $u^{p^h}=v^{p^B}$, the residual factor in $\mu_{p^h}$ itself has a $p^{B-h}$-th root in $\mu_{p^B}$.

It follows from $U_1=Y^m/R$ that $R=C^P$ for some $C\in K$: a root over $F_0$ descends exactly as in the norm-one comparison since $R$ is a unit at the totally ramified $\ell$-places. Then $(C)=\mathfrak b^{q'}$ and
$$
              W=Y^{q'}/C\in V,\qquad W^P=U_1,\qquad \partial W=A^{q'} .
$$
At each $w\mid\ell$ its residue is in $\mu_P$; choose $\zeta\in\mu_P\subset K$ so $W'=\zeta W$ is congruent to one at one selected $w_0$. We still have $NW'=1$ and $\partial W'=A^{q'}$. The identity
$$
         \sigma(D_mW')=(W')^{\binom m2}/U_2^{q'}
$$
makes $D_mW'$ a $P$-th power. The numerator is a $P$-th power since $P\mid\binom m2$, and $v_p(q')=\delta$ gives $\max(B-2\delta,0)+\delta\ge B-\delta$ in the denominator. Write $D_mW'=Z^P$ with $Z$ a unit. Then $\partial Z/(W')^{q'}\in\mu_P$, and reduction at $w_0$ forces this root of unity to equal one. At *every* $w\mid\ell$ inertia fixes the residue field, whence $(W')^{q'}\equiv1$. Since $W'\bmod w\in\mu_P$ and $v_p(q')=\delta$, this implies $(W')^{p^\delta}\equiv1$ at every such place. Now $Y\equiv m$ at all of them, so
$$
       \left(\frac{C}{\zeta m^{q'}}\right)^{p^\delta}\equiv1
                     \pmod{\ell\mathcal O_K}.
$$
This generates $(\mathfrak b/(m))^{q' p^\delta}$, making $x_\ell^{q'p^\delta}=1$. Hence $a\le2\delta$, proving (4). In particular if $\Sha[p^\infty]$ is infinite for every $p\mid m$, both $R$'s admit individual $m$-th roots in $K$ congruent to $m$ simultaneously at every place over $\ell$. The normalization is by one global root of unity, not a separate choice at each prime.

### What remains to reach the topic target

These bounds concern the entire usual primary group, not its finite quotient. In particular a nonzero p-component of this specified ray ideal proves finiteness at that same p, even without an a priori finiteness assumption. The remaining assertion is that these specified ideals have nonzero components at unbounded study primes p. Nonzero ray class groups, other capitulating ideal classes, characteristic-zero nonvanishing of the underlying elliptic unit, and density statements for auxiliary primes at a fixed p do not establish this assertion.
