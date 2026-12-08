# R1392 — 两个固定 Gross 点表及第二条秩二曲线的整周期商

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-two-fixed-gross-point-tables-and-an-integral-quotient-for-the-second-rank-two-curve.md)。以下保留全部证明正文。

# Two fixed Gross-point tables and an integral quotient for the second rank-two curve

Let $E_b:y^2=x^3+b$, $K=\mathbf Q(\sqrt{-3})$, and put
$$
 D=E_{-648},\quad D'=E_{-200},\quad R=E_{-45000},\quad
 R_0=E_{5625},\quad D_0=E_{81},\quad D'_0=E_{25}.
$$
Use the sufficiently large split primes of [the fixed weight-two ordinary first derivative](../notes/2026-12-08-the-fixed-weight-two-split-gross-point-traces-and-the-full-ordinary-first-derivative.md), the same original coefficient place, split basis and connected anticyclotomic generator $\gamma$. Both $D$ and $D'$ have rational rank two. The four reference curves $R,R_0,D_0,D'_0$ have rank zero. We prove a finite sufficient test for the *second* curve which still applies when the first curve's period has higher order. It uses two explicit algebraic-integer tables, defined by fixed weight-two forms at the same split vertices.

Use the symbols $P$ and $J$ for the two *target* systems. The new system $P$ uses the fixed form of $R$ on $B_{5,\infty}$, with the full old numerator character $\xi$ from [the fourth-order toric quotient](../notes/2026-12-08-two-rank-two-curves-in-one-fourth-order-toric-quotient-of-a-fixed-rank-zero-newform.md). The known system $J$ uses the fixed form of $D'$ on the same algebra with character $\xi^{-1}$ from the ordinary first-derivative calculation. All sums below are in the fixed old coefficient lattice at our place. The hypotheses exclude its fixed denominators and ramified primes. No variable-weight eigenvectors enter the tables.

For each system take its full old average $B_i(L)$ on a lattice $L$ at $p$, with the conventions of (2) of the ordinary first-derivative calculation. For $n\ge0$ and $0\le l<p^n$ set
$$
 G_{i,n}(l)=\sum_{\omega\in\mu_{p-1}} B_i(L_{\omega\gamma^l,n+1}),
 \qquad
 L_{a,m}=\{(x,y)\in\mathbf Z_p^2:x\equiv ay\bmod p^m\}.
$$
Both targets have $G_{i,0}(0)=0$. For $n,k\ge1$ define the finite, unstabilized quantities
$$
     N_{i,n,k}=\sum_{l=0}^{p^n-1}(1+p^k)^lG_{i,n}(l),\qquad
     i=P,J.                                                        \tag{1}
$$
Write $v=v_p$, with $v(0)=+\infty$. There is an integral power series $Q_p(T)$ in the connected variable $T=\gamma-1$, constructed below from the two original target measures, with
$$
 \operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}
 (D'/\mathbf Q)\ \le 2\operatorname{ord}_0 Q_p,\qquad
 \operatorname{ord}_0 Q_p=1
 \ \Longleftrightarrow\
 \exists n,k\ge1:\quad
 v N_{P,n,k}<\min\{n+k,\ 2k+v N_{J,n,k}\}.                       \tag{2}
$$
In particular any such finite inequality proves that all of $\Sha(D'/\mathbf Q)[p^\infty]$ is finite. Neither the size nor the nonvanishing of the previous first derivative for $D$ is a hypothesis. We also give joint finite criteria using only the raw second or third binomial moment of $P$.

## The two target measures and cancellation in the integral ring

The true finite old cubic character $\xi$ cuts out the cubic Kummer extension of $K$ for $\sqrt[3]{15}$, and $q=\chi_{-8}\circ N_{K/\mathbf Q}$. Thus for $\Psi=\phi_R$ one has $\Psi\xi=\phi_D,\ \Psi\xi^{-1}=\phi_{D'}$, and the two characters with the extra factor $q$ give $\phi_{D_0},\phi_{D'_0}$ in this order. The two full old test vectors for the same representation $\operatorname{AI}(\Psi/N^{1/2})$ on $B_{5,\infty}$ were constructed explicitly in the fourth-order quotient. At five they use the same division-algebra line, and at three they use the same full toric line because $q_3=1$. At two the reference is the dyadic character $q_2$ at the base vertex, and the target is the actual six-term projection $6P^{\rm triv}_{T_2}\pi_2(\operatorname{diag}(1,4)^{-1})v$ with the indicated old signs. The two complete old test norms, the common archimedean measure and the weight-two global eigenspace are kept in the same algebraic normalization. All $p$-vectors before moving on the tree are spherical.

For each target and reference construct $\Theta_{i,n}$ and its limit $\Theta_i(T)$ by (4) of the ordinary first-derivative calculation. Its proof uses just the adjacency eigenvalue $a_p$, $\alpha+\beta=a_p$, $\alpha\beta=p$, and the $p$ children of every off-apartment positive-depth vertex. For $R$ these are the *same* arithmetic roots as for $D'$: $\phi_R/\phi_{D'}$ is an old character trivial on both primes of $K$ above $p$ on our splitting set. In particular we use the same ordinary root $\alpha$ for both systems. Connected characters are trivial at $2,3,5$ and the old characters split at $p$. Both horizontal neighbors therefore count once at the zeroth layer. Formula (5) of the same proof gives $(1-\alpha^{-1})^2 B_i(L_*)$ as the constant term of each ordinary system. Moreover $G_{i,0}(0)=(a_p-2)B_i(L_*)$. For the two targets the basal spherical toric period vanishes by the actual rank-two central factors; for the two references it is fixed and nonzero, hence a unit away from finitely many primes. Since $p$ splits in $D'[2]$, $\alpha-1$ is a unit for large $p$. Denote the two reference limit series by $\Theta_{P0},\Theta_{J0}$; both are integral units.

For $T^\iota=(1+T)^{-1}-1$ write $A_C=A_{C,p}$ for the primitive bounded ordinary Katz series in the original $\mathfrak q$-avatar. The following two factorizations hold up to integral units, meaning an actual unit of the coefficient power-series ring over the unramified complete DVR:
$$
 \begin{split}
 \Theta_P(T)^2&\ \sim\
 \frac{A_D(T) A_{D'}(T^\iota)}{A_{D_0}(T)A_{D'_0}(T^\iota)},\\
 \Theta_J(T)^2&\ \sim\
 \frac{A_D(T) A_R(T^\iota)}{A_{R_0}(T)A_{D_0}(T^\iota)} .       \tag{3}
 \end{split}
$$
The second is the exact original fixed-weight result with its unit reference restored. Here are the checks for the new first line. For a primitive connected finite character $\chi$ of order $p^n$, move the split vector to $g_{n+1}$ with lattice $L_{1,n+1}$. Evaluation there is one common nonzero Gauss sum on the shell $v(t)=-(n+1)$ in the split Kirillov model; the parent contribution is zero. The two old characters $\xi,\xi q$ have identical complete local component at $p$. Class number one allows compact unit representatives in the adelic torus average, including the global diagonal unit quotient. At three its pure uniformizer idele is represented using the global $\sqrt{-3}$ and units elsewhere, with $p$-ratio $-1$ included in the $\omega$-sum. It retains the original full old test. The normalizer $j\in B^\times(\mathbf Q),\ j^2=-5$, sends $t$ to $\bar t$; its antilinear comparison for each toric functional cancels at $p$ in the quotient because the two local functionals and the moving vectors are the same there. At infinity they are the same, at unmarked primes $j$ fixes the spherical line, and at $2,3,5$ the ratios of the two comparisons are fixed nonzero scalars for the same old embedding. This is the proof of the [normalizer comparison](../notes/2026-12-08-the-normalizer-phase-of-the-two-original-split-toric-periods-and-the-ordinary-reference.md) applied to the two stated local vectors for $\Psi$; the two characters of $C_j$ are not equated separately. The complex Hermitian norm ratio is a fixed scalar times the square of the algebraic toric ratio at this same coefficient embedding.

The same-representation Waldspurger formula with these old tests therefore gives the ratio of
$L_K(\phi_D\chi,1)L_K(\phi_{D'}\chi^{-1},1)$ and
$L_K(\phi_{D_0}\chi,1)L_K(\phi_{D'_0}\chi^{-1},1)$, up to the common old and period scalar. The inverse in the second factor comes from conjugating ideals in the second base-change constituent. Both finite Katz Gauss normalizations cancel in pairs with equal arguments $\chi$ or $\chi^{-1}$, as in the proof of (6) of the fixed weight-two first-derivative calculation. Explicitly the conductor powers at $\mathfrak q$ of the de-ramified character cancel because the two Hecke-character quotients are the old genus character $q$ trivial at this prime. The additive-character generators in each pair can be matched, with other compatible choices giving one group-like unit. The two sixth-power model changes for the quadratic twist $-2$ have the same fixed scale $w=\sqrt{-2}/2$, $w^6=-1/8$; complex lattice periods and ordinary formal periods transform by the same differential homothety. This leaves only fixed algebraic factors from the conductor markings. The fixed old toric factors, Gram ratios and normalizer phases have valuation zero away from finitely many primes. Finite-order characters determine the identity of bounded power series by Weierstrass preparation, since the reference Katz values never vanish. Indeed the three reference curves $R_0,D_0,D'_0$ and the extra companion $R$ have nonzero fixed primitive central values and the same good ordinary root as $D'$ on our splitting set. Thus their constant terms, with the two ordinary Euler factors included, are units for large $p$. This proves (3). It is the split ordinary construction throughout, independent of the signed norm regularizations in the inert calculation.

The second line is a nonzero series by [the entire ordinary square](../notes/2026-12-08-the-entire-ordinary-katz-quotient-as-the-square-of-the-original-quaternionic-period.md). Likewise $A_{D'}$ is nonzero by the ordinary CM main conjecture in positive sign, as in [the ordinary split Selmer comparison](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md) with $D'$ in place of $D$. Dividing in the fraction field, (3) gives
$$
                 (\Theta_P/\Theta_J)^2\sim A_{D'}(T^\iota).
$$
The ring $\mathcal O[[T]]$ is a regular local factorial ring. Each height-one order of $\Theta_P$ is at least the corresponding order of $\Theta_J$, also at the prime over $p$. Hence the quotient
$$
              Q_p(T)=\Theta_P(T)/\Theta_J(T)                        \tag{4}
$$
belongs to the integral power-series ring itself. Complex or $p$-adic constancy of the unit in (3) is not required. The ordinary CM characteristic ideal in the chosen prime component gives
$s_{D'}\le\operatorname{ord}_0 A_{D'}=2\operatorname{ord}_0 Q_p$: restriction from $\mathbf Q$ identifies the rational group with the conjugation invariants over $K$, projection to the chosen CM summand is an isomorphism on those invariants, and restriction up the anticyclotomic tower is injective since the nontrivial tame character on $D'[\mathfrak q]$ survives a pro-$p$ extension. These are precisely the sign-$+1$ control and augmentation-order argument of the ordinary split comparison, applicable because $D'$ also has two independent rational points, known even analytic rank and sign $+1$. In particular $Q_p(0)=0$. If the whole usual $\Sha(D'/\mathbf Q)[p^\infty]$ is infinite, usual parity gives $s_{D'}\ge4$ and $Q_p\in T^2\mathcal O[[T]]$. This conclusion has cancelled the actual potentially higher-order zero of the first curve.

For example at a primitive $\chi$ with $\chi(\gamma)=\zeta$ for which the two finite raw sums are nonzero, their valuation difference, normalized by $v_{\zeta-1}(\zeta-1)=1$, is at least one. A difference equal to one implies finiteness for $D'$. Indeed the two raw sums are the primitive finite Fourier transforms of $G_{i,n}$, their ordinary factors are the same $\alpha^{-(n+1)}$, and their ratio equals $Q_p(\zeta-1)$. The full finite criterion (2) also detects a simple zero with leading coefficient divisible by $p$.

## A single raw shell at an integral test argument

At $x=p^k$, $k\ge1$, the reduction of any integral series $F(T)$ modulo $(1+T)^{p^n}-1$ computes $F(x)$ modulo $p^{n+k}$. This follows from $v((1+x)^{p^n}-1)=n+k$. Applying this fact to the ordinary group-ring expression, the multiplicity of the parent raw sum is
$$
 D_{n,k}=\sum_{s=0}^{p-1}(1+p^k)^{s p^{n-1}}\equiv p\pmod{p^{n+k}} .
$$
In fact $y=(1+p^k)^{p^{n-1}}-1$ has valuation $n+k-1\ge1$. In $\sum_{s=0}^{p-1}(1+y)^s$ the linear coefficient is $p(p-1)/2$ and terms of degree at least two have valuation at least $2(n+k-1)\ge n+k$. The sum over $l=r+s p^{n-1}$ is therefore $D_{n,k}(1+p^k)^r$. This includes $n=1$: the unweighted first-shell parent aggregate is $G_{i,0}(0)=0$. Put $N_{i,0,k}=0$ and $I_n=\alpha^{-(n+1)}N_{i,n,k}$. For each of the two targets we have
$$
      I_n=\Theta_i(x)+(p/\alpha^2)I_{n-1}+O(p^{n+k}) .
$$
All coefficients and all raw values in this formula are in the chosen valuation ring. Write $r=p/\alpha^2$, so $v(r)=1$. On iterating, the error introduced at depth $j$ is multiplied by $r^{n-j}$ and belongs to $p^{n+k}$ at the final depth. The missing geometric tail $r^n\Theta_i(x)/(1-r)$ also belongs to $p^{n+k}$ since $\Theta_i(0)=0$. Consequently
$$
  (1-p/\alpha^2)\alpha^{-(n+1)}N_{i,n,k}
                   \equiv\Theta_i(p^k)\pmod {p^{n+k}}.             \tag{5}
$$
The common factor on the left is a unit. If the inequality in (2) holds then $vN_P<n+k$ and $v\Theta_P(p^k)=vN_P$. By (4), $v\Theta_J(p^k)\le v\Theta_P(p^k)$, so it also is below $n+k$ and equals $v N_J$. We have $v Q_p(p^k)<2k$, which rules out a zero of order at least two for an integral series. Conversely, for a simple zero with leading coefficient of valuation $c$, all sufficiently large $k$ satisfy $vQ_p(p^k)=k+c<2k$. The nonzero series $\Theta_J$ does not vanish at $p^k$ for all sufficiently large $k$, by its finite order at zero. Fix such a $k$ and then take $n+k$ above both finite valuations. Equation (5) gives exactly the finite inequality in (2). This proof only divides the analytic series after proving integral divisibility. At the finite stage every comparison uses integers, including when the denominator is very small at the chosen place.

## Joint binomial tests and the split coordinates

Let
$$
 S_{n,j}=\sum_{l=0}^{p^n-1}\binom lj G_{P,n}(l),\qquad S_{0,j}=0,
 \qquad j=2,3 .
$$
For $1\le i\le j<p$, $\binom{p^n}{i}$ is divisible by $p^n$. Thus reduction in the finite group ring recovers $[T^j]\Theta_P$ modulo $p^n$. For $p>5$, the sum of $\binom{r+s p^{n-1}}j$ over $s\bmod p$ equals $p\binom rj$ modulo $p^n$. At $n=1$ the only $r$ is zero and the sum is $\binom p{j+1}$, a multiple of $p$. At $n\ge2$ use the degree-$j$ polynomial over $\mathbf Z_p$. The first correction contributes a multiple of $p^{n-1}\sum_s s$, and higher corrections have $2(n-1)\ge n$. We obtain
$$
 [T^j]\Theta_P\equiv \alpha^{-(n+1)}
             (S_{n,j}-(p/\alpha)S_{n-1,j})\pmod {p^n}.             \tag{6}
$$
Induction shows that the first $n$ with $S_{n,j}\notin p^n\mathcal O$, when it exists, is $1+v_p([T^j]\Theta_P)$. The two rank-two factors in (3) give $\Theta_P\in T^2\mathcal O[[T]]$. If either curve has infinite whole primary group, $\operatorname{ord}_0\Theta_P\ge3$. If both do, that order is at least four. A failure for $j=2$ therefore proves finiteness for both curves, and a failure for $j=3$ proves finiteness for at least one. The order arguments use the true $D'$ quotient as well as the already proved bound for $D$. They do not require any inversion parity for either old toric character.

For an explicit split-coordinate realization of (1) and (6), apply the fixed old Shimizu and Brandt identity (5)–(6) in [the two-CM-field old projection](../notes/2026-12-08-both-cm-fields-in-the-actual-old-test-for-the-fourth-order-toric-quotient.md) to the $P$-rows. Its finite good Hecke polynomial, nonzero old return scalar, divisor of six global units, old coefficient function $c$ including the primitive $(1,4)$ shell at two, and the quaternionic order congruence are all fixed. They reindex the norms as
$$
     Na+5Nb=12d\,p^{n+1},\qquad a\equiv b\bmod\delta,\qquad
     \delta=\sqrt{-3}.
$$
These old identities occur away from $p$. At $p$ use the original primitive kernel lattice after taking the adjugate as in that reindexing. With the two embeddings denoted $+$ and $-$, the matrix for $a+bj$ has rows $(a_+,-5b_+)$ and $(b_-,a_-)$. Multiplying the rows by the two units from $\delta^{-1}$ preserves the kernel. A primitive matrix of determinant valuation $m=n+1$ defines a unit line $(u,1)$ exactly in the following two disjoint cases:
* Both $a_+,b_+$ are units. Then $u=5b_+/a_+\bmod p^m$. The lower equation follows from the determinant congruence.
* Both $a_-,b_-$ are units and both $a_+,b_+$ are nonunits. Then $u=-a_-/b_-\bmod p^m$. The upper equation follows in the same way.

In fact a primitive matrix has at least one row with a unit pivot, and if its kernel has both coordinates units then that whole row must have both entries units. In the second case the determinant congruence precludes having just one unit in the upper row. Conversely either case yields a free primitive unit kernel line. On the overlap of the two possible unit-row formulas they give the same label modulo $p^m$, which is why the second sum excludes the first case. Unbalanced valuations between the two embeddings cannot be discarded. The old reindexing multiplies the adjugate on the left by matrices invertible at $p$; hence the kernel line in this description is the original line. Its tame orbit is already counted by summing all unit lines. The integer $l\in[0,p^n)$ is given by $\log_\gamma\langle u\rangle\bmod p^n$. For (1) its weight is equivalently $(1+p^k)^{\log_\gamma\langle u\rangle}\bmod p^{n+k}$, independent of the $p$-adic lift of the unit line. The binomial tests (6) have the same representative independence modulo $p^n$. This makes explicit which two sets of split-coordinate terms enter the complete joint moment.

The bases and the values of all old class functions are fixed as $n,k,p$ vary. The congruences in (2), (5) and (6) retain moving determinant shells. The argument supplies no lower bound for their failure over infinitely many study primes.
