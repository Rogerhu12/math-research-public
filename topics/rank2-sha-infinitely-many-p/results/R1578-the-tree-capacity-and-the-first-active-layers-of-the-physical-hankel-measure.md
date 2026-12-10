# R1578 — The tree capacity and first active layers of the physical Hankel measure

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-tree-energy-of-the-actual-support-and-the-local-hankel-coefficient-on-unequal-residue-disks.md)。以下保留全部证明正文。

# The tree energy of the actual support and the local Hankel coefficient on unequal residue disks

Fix $p,L,\mu,\nu,\lambda,\tau$ as in [the simultaneous-disk theorem](../notes/2026-12-10-simultaneous-active-disks-in-the-full-determinantal-ideal-of-the-ordinary-and-signed-hankel-ratios.md). All statements use the original numerator ideal $J_m(L)$ on its positive tail, with the marked coefficient place outside the fixed normalization set. Assume the whole usual primary group is infinite. Let
$$
       B_i=a_i+p^{s_i}\mathbf Z_p,\quad 1\le i\le l,
$$
be any finite disjoint family of disks whose union supports the actual measure $\mu$, and suppose its mass and first moment vanish separately on each $B_i$. Full finite partitions of $\mathbf Z_p$ satisfying these lower moment equalities are allowed. A disk can be omitted under the support hypothesis if the measure restricts identically to zero there, a stronger condition than zero mass. Call $i$ active if some one of its $p$ children has nonzero mass or first moment, and put $I=\{i:i\ \text{active}\}$. Assume $I\ne\varnothing$.

For $i\ne j$ set $v_{ij}=v_p(a_i-a_j)$ and put $v_{ii}=s_i$. There are positive rational $c_i$ with $\sum c_i=1$ and a common number $\mathcal E$ satisfying
$$
              \sum_j v_{ij}c_j=\mathcal E\qquad(1\le i\le l).
 \tag{1}
$$
The following bound keeps the actual active proportion measured by these currents:
$$
      \limsup_{m\to\infty}\frac{v_{\mathfrak p}J_m(L)}{m^2}
                      \le\frac{\tau+\mathcal E}{\sum_{i\in I}c_i}.
 \tag{2}
$$
In particular if all the disks in this support cover are active then (2) is at most $\tau+\min_i s_i$, even when the depths and the numbers of branches at intermediate nodes differ. On a native inert stride the limit in this case is $\tau+\mathcal E$; the same equality holds on a native ordinary stride if $L\ge\tau+\mathcal E$. For a finite partition into equal-depth disks (2) recovers the previous simultaneous-parent estimate when every disk is retained.

To obtain (1), use the finite prefix tree of these disks, with the depth-zero disk as root, one edge of length one for each digit, and the $B_i$ as leaves. Send total current one from the root to grounded leaves. At each branching, the conductance of a child branch is the reciprocal of one plus the effective resistance of its subtree, taking resistance zero at a leaf. Splitting the current proportionally to these positive rational conductances gives positive rational currents $c_i$ at all leaves. The potential drop along each path equals the same root potential. The current on an edge is the sum of the $c_j$ in the subtree below it. Two paths share exactly $v_{ij}$ edges (with $s_i$ on the diagonal). This proves (1). The energy is the sum of squared edge currents, equivalently $\sum_{ij}v_{ij}c_i c_j=\mathcal E$. Any unit current to the leaves has energy at least this one: subtract the equilibrium current and use (1) to make the cross term zero. Sending all current to any one leaf proves $\mathcal E\le\min_i s_i$. The depth-zero singleton has $\mathcal E=0,c_1=1$.

## One polynomial on the entire support cover

Write $c_i=w_i/D$ in positive integers with $D=\sum_i w_i$, and $\beta=D\mathcal E=\sum_jv_{ij} w_j\in\mathbf Z_{\ge0}$. Put $y(t)=(\exp(\lambda t)-1)/\lambda$, $Z=\exp(\lambda t)$, $y_i=y(a_i)$, and use
$$
        P(Y)=p^{-\beta}\prod_i(Y-y_i)^{w_i},\qquad
        K(Z)=p^\beta\lambda^D P(y)
                   =\prod_i(Z-\exp(\lambda a_i))^{w_i}.
 \tag{3}
$$
On the $i$-th disk put $u=(y-y_i)/p^{s_i}$. It is an integral analytic coordinate, reducing to $(t-a_i)/p^{s_i}$ on the children, and has integral overconvergent inverse in the latter coordinate. In this coordinate $P(y_i+p^{s_i}u)$ has integral coefficients and reduces to a nonzero constant times $u^{w_i}$. Indeed the diagonal factor has valuation $w_i s_i$ before its power of $u$, and every other factor has valuation $w_j v_{ij}$ times a polynomial unit on the disk. These valuations sum to $\beta$. We use the full degree $w_i$ map. No extraction of a $w_i$-th root or invertibility of $w_i$ at $p$ is needed.

Here is the simultaneous approximation with degree control. For every $i$ and $k\ge0$ the function equal to $u^k$ on $B_i$ and zero on the other disks has on this union a unique representation
$$
     \sum_{e=0}^{D-1} y^e\sum_{j\ge0}b_{e,j}(i,k)P(y)^j,\qquad
     |b_{e,j}(i,k)|_p\le C\min\big(1,R^{k/w_i-j}\big)
 \tag{4}
$$
for fixed $R>1,C$ independent of $i,k,j$. We give the finite algebra argument to account for the multiplicities. On the disk $|W|\le1$, Weierstrass preparation of $P(y_i+p^{s_i}u)-W$ gives a monic degree $w_i$ factor in $u$. Polynomial division by this factor realizes the local coordinate algebra as a free module over $K_0\langle W\rangle$ with basis $1,u,\ldots,u^{w_i-1}$, where $K_0$ is the complete coefficient field. Here all terms of degree larger than $w_i$ have strictly smaller norm than the unit leading term of degree $w_i$, and the lower coefficients have norm at most one. The remainder of $u^k$ in this basis has coefficients of norm at most one, by Weierstrass division. In the coordinate $Y$ these monic local factors, with the corresponding scalar changes, divide the monic global polynomial $\prod_j(Y-y_j)^{w_j}-p^\beta W$. To see divisibility directly divide the global polynomial by the local monic factor as polynomials in $Y$; after changing to $u$ its Weierstrass remainder is zero. The resultant of every two different local factors is an analytic unit. All their roots remain in the respective disjoint disks at each geometric $W$; the absolute value of each cross difference is the fixed $|y_i-y_j|_p$. Their product is the global polynomial by degrees. The Chinese remainder map thus has a bounded inverse from the direct sum of the local free modules to the global module on $1,Y,\ldots,Y^{D-1}$.

The same argument holds for $|W|\le R$ and $|u|\le R^{1/w_i}$ for all $i$ after fixing $R>1$ sufficiently close to one. The disks remain disjoint. In the scaled Gauss norms the leading degree again dominates all higher terms, and division of $u^k$ costs at most $R^{k/w_i}$ in the local basis with its scaled norms. One may carry out the argument over a finite extension containing scalars of these finitely many radii, then descend the resulting coefficients by uniqueness. The two bounded Chinese remainder inverses prove (4) by the coefficient Gauss bounds. This also proves convergence of the expansions for all the primitive evaluations below.

For estimates on these primitives we have, with $0\le e\le2D$,
$$
                 |\nu_{B_i}(y^e P(y)^j)|_p\le C'(j+1)^2 .
 \tag{5}
$$
In the local coordinate $t'= (t-a_i)/p^{s_i}$ the primitive is $p^{2s_i}$ times a second primitive for an integral measure, since the two moments vanish on that disk. Its monomials have norm at most $(n+2)^2$ after evaluation. The local expansion of $y^e P(y)^j$ has unit-disk Gauss norm at most one and at most exponential growth in $j$ on a fixed slightly enlarged disk. Splitting this expansion at a sufficiently large fixed multiple of $j+1$ bounds its evaluation by $C'(j+1)^2$. The full functional on all polynomial tests is $\sum_i\nu_{B_i}$ by the support and separate lower-moment hypotheses.

## Weighted rectangular tests before taking any ideal

Fix an integer $a\ge1$, put $q=p^H$, and let $H$ tend to infinity. For each active $i$ use $w_i a q$ local columns and $(w_i a+p-1)q$ local rows. The tests have local degrees $k$ ranging from zero to one less than the corresponding dimension. In (4) truncate each test at
$$
                     j\le \lceil k/w_i\rceil+J_H ,
 \qquad J_H=O_{p,L,a,\{B_i\}}(1+\log q).
 \tag{6}
$$
Call the resulting global polynomial test $U_{i,k}(y)$. Any fixed desired precision can be achieved, for all pairs under consideration, in
$$
 q\left(\nu(U_{i,k}U_{i',k'})-
       \mathbf1_{i=i'}\,\nu_{B_i}(u^{k+k'})\right).
 \tag{7}
$$
In fact in a product of the full expansions each omitted index exceeds its own $k/w_i+J_H$. The other coefficient is bounded uniformly and likewise decays geometrically past its own degree threshold. Formula (5) loses at most $O((j+j'+1)^2)$ for such a pair. Since all local degrees are $O(q)$, the geometric tail in $J_H$ pays this loss and any desired fixed precision. The factor $q$ in (7) has norm $q^{-1}$. This estimate is uniform over the simultaneous rectangle. The full products are supported on the intersection of their specified disks.

On $B_i$ write $t' = T_i(u)$, where $T_i(0)=0$, $\bar T_i(u)=u$, and $T_i'$ is an integral unit. Write $\kappa_i$ for the minimum valuation of the true child mass and $t'$ first moment on the nonzero children of $B_i$. It is finite for active $i$. The [rectangular Padé residue theorem](../notes/2026-12-10-the-residues-of-the-hankel-pade-matrices-and-the-full-quadratic-limit-at-an-active-first-layer.md), with local weights $T_i'(W)(A_{i,j}-T_i(W)B_{i,j})/p^{\kappa_i}$ for those two child readings, applies with block size $w_i a$ and with $p-1$ extra block rows. Multiplication by $q/(p^{2s_i}p^{\kappa_i})$ gives the scaling in each block. It applies to the direct sum of all active blocks after substitution of our actual global tests, since (7) can be taken to accuracy exceeding $\max_i(2s_i+\kappa_i)$. As in the [simultaneous equal-depth proof](../notes/2026-12-10-simultaneous-active-disks-in-the-full-determinantal-ideal-of-the-ordinary-and-signed-hankel-ratios.md), the integral polynomial left inverses, the bounded number of wrap rows, and saturation of a bounded-rank correction give a nonzero minor of the unscaled pairings with
$$
     m_H=a q\,W_I-O_{p,L,a,\{B_i\}}(1),\qquad
     v(\det)\le O_{p,L,a,\{B_i\}}(m_H\log(2m_H)),\qquad W_I=\sum_{i\in I}w_i .
 \tag{8}
$$

Every polynomial test in (6) becomes integral in $Z$ after multiplying by $(p^\beta\lambda^D)^{\lceil k/w_i\rceil+J_H}$ and by a fixed scalar independent of $k,H$. Indeed $K(Z)$ is monic integral, $y^e=(Z-1)^e/\lambda^e$ has $e<D$, and the unit-disk coefficient bound (4) pays one fixed denominator. Thus the costs of the truncation margins and these fixed scalars are $O(m_H\log(2m_H))$. Integral linear combinations of actual integer rows and columns transfer (8) to the unmodified ideal by Cauchy–Binet. The sum of the quantities $k/w_i$ on all the selected rows and columns is at most
$$
         (a q)^2 W_I+O_{\{w_i\},p}\big(aq^2+q^2+aq\big).
 \tag{9}
$$
For the columns sum $k/w_i$ up to $w_i a q-1$. For the rows sum up to $(w_i a+p-1)q-1$, which bounds every possible selection; expansion of these squares gives (9). The indicated constants in this estimate are independent of $a$. Hence the leading upper coefficient is at most $(D\tau+\beta)/W_I$ times $1+O_{\{w_i\},p}(1/a)$ at these sizes. Positive-tail transfer includes the ordinary inner-ball error just as in the rectangular theorem. Taking all $a$ in a fixed long interval $[A,pA+2]$, monotonicity of the analytic determinantal minima fills the intervening sizes; then let $A$ grow. This proves (2).

For completeness, the extra lower bound on the native stride uses monic polynomials $Q_0(Y)^{\lfloor n/D\rfloor}Y^{n\bmod D}$ with $Q_0=p^\beta P$. The normalized polynomials with $P$ instead have the moment bound (5) on every disk. The monic change of basis gives valuation at least $\tau n+\beta\lfloor n/D\rfloor$ for the coefficient on this normalized basis in each integer-grid argument. Summing the two increasing degree lists in Cauchy–Binet, with their $O(\log(n+2))$ individual losses from (5), gives $(\tau+\beta/D)m^2-O(m\log(2m))$ for every native analytic minor. In the ordinary positive tail each inner-ball entry has valuation at least $2Lm-O(\log(2m))$ uniformly over sums at least $2m$, so the same bound holds for the true minors when $L\ge\tau+\beta/D$. Inert evaluation is exact. This proves the stated equalities when $\sum_{i\in I}c_i=1$.

The weights and the active set in (2) belong to this particular finite cover and to the true first two child moments of the ratio. A proof that a physical family of such covers has sufficiently large active current uniformly as the research prime varies would be arithmetic input additional to the transfer just proved.

## 补证：The true active children from one integrally corrected theta layer

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-active-children-of-the-physical-hankel-measure-from-one-integrally-corrected-theta-layer.md)。以下保留全部证明正文。

# The active children of the physical Hankel measure from one integrally corrected theta layer

Let $\mathcal F\in\mathcal O[[T]]$ be the bounded ratio for the actual target and rank-zero reference in the [native Hankel comparison](../notes/2026-12-10-a-quadratic-upper-bound-for-the-actual-hankel-numerator-ideals-from-a-cyclotomic-pole-of-the-native-measure.md). We work at a good marked prime outside the fixed normalization set. The coefficient DVR is unramified, with $v(p)=1$. Use $X=1+T$ and the physical coordinate on the principal group $\mathbf Z_p$. Suppose the usual primary group is infinite, so the mass and first moment of the ratio measure $\mu$ are zero. This note relates the first active depth and its active parent count to one invariant of the true target numerator. At inert primes this invariant has an integral extraction from a single full, oriented, finite quaternionic theta layer.

For $n\ge0$, $N=p^n$, put
$$
 \omega_n=X^N-1,\qquad
 \mathcal B_n=\mathcal O[[T]]/(\omega_n^2)
              =\mathcal O[X]/((X^N-1)^2).
$$
The equality uses monic distinguished division in $T$. Write $f_n$ for the image of $\mathcal F$. If $f_n\ne0$, let $\kappa_n$ be the largest integer $k$ for which $f_n\in p^k\mathcal B_n$ and put
$$
 \lambda_n=\operatorname{ord}_T(\overline{p^{-\kappa_n}f_n})
                    \quad\text{in }k[T]/(T^{2N}),\qquad 0\le\lambda_n<2N.
 \tag{1}
$$
Here the order is the least nonzero exponent, not a choice of a generator for a local eigenline. Multiplication by a bounded Iwasawa unit preserves $f_n=0$, $\kappa_n$ and $\lambda_n$: the quotient is finite free, and a residual unit has order zero at $T=0$. Inversion $X\mapsto X^{-1}$ also preserves both numbers. Thus the physical numerator gives exactly the same invariants when its actual marked denominator is a unit. The split statement applies to the bounded units-only measures with their original ordinary Euler normalization; it does not remove the inner-ball error from the finite positive-weight ratio.

Let $\lambda=\operatorname{ord}_T(\bar{\mathcal F}_0)$, where $\mathcal F_0$ is obtained by dividing the nonzero full series by the largest common power of $p$. If $\lambda<2N$ then $\kappa_n$ equals that global common valuation and $\lambda_n=\lambda$. At larger $\lambda$ the finite two-jet reading (1) can differ and retains the actual information.

## The digit estimate on the true measures

For $0\le j<N$ write
$$
 m_j=\int_{j+N\mathbf Z_p}d\mu,\qquad
 e_j=\int_{j+N\mathbf Z_p}\frac{t-j}{N}\,d\mu .
$$
In $\mathcal B_n$, where $\eta=X^N-1$ satisfies $\eta^2=0$, there is the exact expansion
$$
             f_n=\sum_{j=0}^{N-1}X^j(m_j+e_j\eta).
 \tag{2}
$$
Indeed $X^{j+Nu}=X^j(1+u\eta)$ there for every $u\in\mathbf Z_p$, first for nonnegative integer $u$ and then by continuity. The $2N$ indicated basis elements are an integral basis by monic division. Since $\int_{j+N} t\,d\mu=jm_j+N e_j$, (2) vanishes precisely when both original lower moments vanish on every depth-$n$ disk. In particular the first active depth $h$ in the [simultaneous-disk estimate](../notes/2026-12-10-simultaneous-active-disks-in-the-full-determinantal-ideal-of-the-ordinary-and-signed-hankel-ratios.md) is the first $n$ with $f_n\ne0$. It is finite since a nonzero bounded measure cannot have zero mass on every compact open disk. At $d=p^{h-1}$ one has
$$
       2d\le\lambda,\qquad
       2d\le\lambda_h<2pd,\qquad
       h\le 1+\lfloor\log_p(\lambda/2)\rfloor .
 \tag{3}
$$
In fact $f_{h-1}=0$ gives divisibility of $\mathcal F$ by $(X^d-1)^2$ in the integral Iwasawa ring, which persists upon division of a common power of $p$ by monic division. For the finite normalized $p^{-\kappa_h}f_h$ use the projection to the torsion-free $\mathcal B_{h-1}$ to see that its projection remains zero. In the residual truncated ring the required divisor is $T^{2d}$.

Write $\lambda_h=d b+\gamma$, with $0\le\gamma<d$, and write the base-$p$ digits of $\gamma$ as $\gamma_i$ for $0\le i<h-1$. For the number $s$ of genuinely active parents modulo $d$ we have
$$
                 s\ge\prod_{i=0}^{h-2}(\gamma_i+1).
 \tag{4}
$$
The empty product is one. More precisely, the proof gives a family of active parents in which at depth $j\le h-1$ there are at least $\prod_{i<j}(\gamma_i+1)$ occupied prefixes, each of the selected prefixes having at least $\prod_{j\le i<h-1}(\gamma_i+1)$ selected full descendants. All statements concern characteristic-zero activity.

To verify (4), express the unique representative in (2) by grouping $X$ powers modulo $d$. After normalization and reduction it has the form
$$
           \sum_{A=0}^{d-1} X^A G_A(X^d-1),\qquad \deg G_A<2p .
$$
Grouping in this way is an integral change of basis. A nonzero $G_A$ implies that at least one of the children of this particular $A$ has nonzero original mass or first moment by (2). In characteristic $p$, $X^d-1=T^d$. With $b_0=\min_A\operatorname{ord}G_A$, read the coefficients of degree $b_0$ in the $G_A$ as $c_A$. Then $C(X)=\sum_{A<d}c_A X^A$ is nonzero of degree $<d$. The full order is $db_0+\operatorname{ord}_{X=1}C$, so $b_0=b$ and $\operatorname{ord}_1 C=\gamma$.

For any polynomial of degree $<p^v$ with exact multiplicity $\gamma$ at one, its monomial support has at least $\prod(\gamma_i+1)$ entries. Split it as $\sum_{a<p}X^a C_a(X^p)$. For the least multiplicity $u$ among the nonzero $C_a$ at one, retain the leading coefficients $\xi_a$ at that degree. As above the total order is $pu+\operatorname{ord}_1(\sum_{a<p}\xi_a X^a)$. Thus the latter order is $\gamma_0$ and $u=\lfloor\gamma/p\rfloor$. A degree-$<p$ polynomial of multiplicity $\gamma_0$ must have at least $\gamma_0+1$ nonzero monomials: the ordinary binomial-coordinate Vandermonde on any at most $\gamma_0$ distinct indices has full column rank in its first such number of rows. On those surviving residues apply the same argument to $C_a$ and iterate. This proves both assertions, including the counts within their selected prefixes. Algebraically the bound is sharp, as $(X-1)^\gamma$ shows by its digit factorization. Other data of the specific section might strengthen it.

Combining with the true positive tail gives
$$
 \limsup_m \frac{v_{\mathfrak p}J_m(L)}{m^2}
       \le
 \frac{p^{h-1}\tau+(p^{h-1}-1)/(p-1)}
      {\prod_{i<h-1}(\gamma_i+1)},\qquad \tau=1+v_pL .
 \tag{5}
$$
Only the first active level and the genuine finite numerator invariant enter this estimate. In particular the assertion on $s$ does not require multiplication by the reference to preserve a list of individual parent masses.

## Recovering the invariant from the original inert quaternionic layer

Use the oriented signed comparison at a good admitted inert $p$; retain its integral units, including the unit comparing the true target and the true reference. Write $\tau_0$ for the finite group generator corresponding to $X$ in that source. Put
$$
 \Psi_H=(X-1)\prod_{1\le i\le H}\Phi_{p^{2i-1}}(X),
 \qquad P_H=\prod_{1\le i<H}\Phi_{p^{2i}}(X),
 \qquad P_H\Psi_H=X^{p^{2H-1}}-1 .
$$
At even vertex depth $2H$ and principal group of order $p^{2H-1}$ the actual unnormalized coefficient polynomial $b_H$ of the [oriented toric comparison](../notes/2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md) is $P_H a_H$ in the full finite group ring. Its integral $a_H\bmod\Psi_H$ is the image of a bounded unit times the native numerator or its inversion, with the original reference unit included when written in ratio form. Here only this already identified native row is used. To recover $a_H$ first use this exact divisibility in $\mathcal O[X]/(P_H\Psi_H)$: multiplication by the monic $P_H$ identifies $\mathcal O[X]/(\Psi_H)$ with its principal ideal there. In particular there is no division by a zero divisor on a lower layer.

In the target $\mathcal B_n$ every integer $\ell>n$ gives exactly
$$
 \Phi_{p^\ell}(X)
      =\sum_{j=0}^{p-1}(1+\eta)^{j p^{\ell-1-n}}
      =p\left(1+\frac{p-1}{2}p^{\ell-1-n}\eta\right) .
 \tag{6}
$$
The factor in parentheses is a unit. Consequently every lift ambiguity from $a_H\bmod\Psi_H$ has image divisible in the whole $\mathcal B_n$ by at least $p^{H-\lfloor(n+1)/2\rfloor}$ whenever the exponent is nonnegative. The remaining factors in $\Psi_H$ are retained and integral. For $f_n\ne0$, taking
$$
                       H\ge\lfloor(n+1)/2\rfloor+\kappa_n+1
 \tag{7}
$$
therefore recovers both $\kappa_n$ and the exact order $\lambda_n$ by a single corrected raw theta layer: apply (2) and (1) to the image of any lift, with the known unit or inversion immaterial. Equivalently, one can increase $H$ until a nonzero digit is found before the guaranteed error, without assuming $\kappa_n$ known in advance. If the finite reading remains zero modulo the currently proved precision it gives only a lower bound on its valuation.

At primitive characters the integral Pollack factor, the bounded theta comparison unit and the inversion convention are all present in this procedure. Neither a unit of one raw coefficient on a fine cylinder nor fixed-prime equidistribution gives a uniform value of $H$ in (7), a bound on the digits of $\gamma$, or a positive lower bound for their product divided by $d$ as $p$ varies. Those would be further arithmetic information on this particular curve.

## 补证：A fixed positive-sign anticyclotomic layer for all sufficiently large study primes

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-fixed-positive-sign-anticyclotomic-layer-as-the-study-prime-varies.md)。以下保留全部证明正文。

# A fixed positive-sign anticyclotomic layer as the study prime varies

Let $K=\mathbf Q(\sqrt{-3})$ and let $\psi$ be the arithmetic Hecke character of $E:y^2=x^3+225$. Let $\Gamma_p$ be the anticyclotomic $\mathbf Z_p$-extension group of $K$. There is an absolute integer $n_0$ with the following property. Fix any $n\ge n_0$. For all sufficiently large good rational primes $p$, **every** character $\chi$ of $\Gamma_p$ of exact order $p^n$ for which the primitive functional equation has positive sign satisfies
$$
                         L(1,\psi\chi)\ne0.                              \tag{1}
$$
The threshold on $p$ may depend on the fixed $n$. At a split prime the sign is positive at every such layer. At an inert prime it is positive for odd $n$. In particular a single fixed odd $n$ works at both reductions. The proof also works simultaneously for a fixed finite list of CM twists of the same elliptic curve, using only the layers on which the character in question has positive sign.

In the actual ordinary and signed Hankel measures for this curve, an exact-order $p^n$ character value is consequently nonzero on that fixed layer for all sufficiently large admitted $p$. In particular, under the infinite usual-primary hypothesis the first depth at which the two moments on the residue disks are not all zero is bounded independently of $p$. At inert primes a fixed number of the original quaternionic levels suffices to recover the first nonzero integral digit of the two-jet quotient at the chosen depth $n$. Neither statement controls the first derivative at augmentation.

## The primitive average with its dual and finite factors

Write $P=\log p$, $Q=p^{n+1}$, and let $H_n$ denote the kernel of the ideal map to $\Gamma_p/p^n$. The pure characters of this quotient have trivial tame component. To see the conductor and size explicitly, class number one gives the ring class group from
$(\mathcal O_K/p^{n+1})^\times/(\mathbf Z/p^{n+1})^\times$ by dividing by the image of $\mu_6$. Before dividing, the tame order is $p-\chi_K(p)$ and the principal quotient is cyclic of order $p^n$, by the local logarithm. Here $\chi_K$ is the quadratic Dirichlet character of $K$. The prime-to-$p$ quotient by global units preserves that entire principal group. The conductor of every exact-order character is $(p^{n+1})$. An arbitrary fixed coset of $H_n$ therefore lies on at most $p+1$ projective directions modulo $Q$; an $H_{n-1}$ coset satisfies the same bound modulo $Q/p$. A direction is the orbit of a unit of $\mathcal O_K/Q'$ under multiplication by a rational unit modulo $Q'$. Including all unit representatives in this bound is harmless.

The fixed conductor of $\psi$ is $(90)$. On positive rational principal ideals prime to the conductor we have $\psi((k))=k\chi_K(k)$, by the central character of the weight-two CM form. On ideals coprime to the conductor the absolute value of $\psi$ is the square root of the norm. For a twist from one of the stated positive branches, conjugating ideals identifies the two Dirichlet series on the two sides of its functional equation. The gamma factor is the one of a weight-two holomorphic form, and the conductor of its induction to $\mathbf Q$ is $|D_K|N(\mathfrak f_\psi)Q^2$. Splitting the Mellin integral at the Fricke fixed point gives the exact central formula
$$
 L(1,\psi\chi)=2\sum_{(\mathfrak a,90p)=1}
    \frac{\psi(\mathfrak a)\chi(\mathfrak a)}{N\mathfrak a}
               \exp\left(-c_\psi N\mathfrak a/Q\right),\qquad
 c_\psi=\frac{2\pi}{\sqrt{|D_K|N(\mathfrak f_\psi)}}.                  \tag{2}
$$
Indeed the two half integrals at $s=1$ agree and integrating each exponential gives the displayed weight. The sign is constant on the primitive orbit. For the split local pair the inverse unit characters have opposite Gauss phases whose product is $\chi_{\mathfrak p}(-1)=1$ after normalization; their uniformizer factors cancel in the anticyclotomic pair, with the unramified CM character factors on the two sides having unitary product one. At old split pairs the conjugate unramified factors cancel, and the inert and ramified old uniformizers have trivial wild anticyclotomic value (at $3$ its square is rational). This keeps the sign of $E$, which is positive. For the inert twists the sign is $(-1)^{n+1}W(\psi)$ by the local sign calculation of [Agboola–Howard, Proposition 3.1 and Remark 3.2](https://arxiv.org/pdf/math/0401124); see also [Burungale–He–Kobayashi–Ota, §1.1.1](https://arxiv.org/pdf/2408.13932). For the functional equation and the Galois invariance of vanishing, see [Jia, §§2–3](https://arxiv.org/pdf/2412.05867). We use the fixed-old-field argument for this curve below. The varying-prime estimate in (1) will come from counting directions with both a small-prime sieve and a reciprocal weight.

Take $a=1/16$, $X=Q^a$, $y=P^3$. Let $\mathfrak D_y$ be the squarefree product of the prime ideals of norm at most $y$ away from $90p$. Multiply (2) by
$$
 M(\chi)=\sum_{\mathfrak d\mid\mathfrak D_y,\ N\mathfrak d\le X}
       \frac{\mu_K(\mathfrak d)\psi(\mathfrak d)\chi(\mathfrak d)}
            {N\mathfrak d}.
$$
Averaging over the characters of exact order $p^n$ uses precisely
$p\,1_{H_n}/(p-1)-1_{H_{n-1}}/(p-1)$. In each of the two kernels, denoted by $H$, the sum before this linear combination and the factor $2$ is
$$
 T(H)=\sum_{\substack{\mathfrak b\in H\\(\mathfrak b,90p)=1}}
 \frac{\psi(\mathfrak b)}{N\mathfrak b}
 \sum_{\substack{\mathfrak d\mid(\mathfrak D_y,\mathfrak b)\\N\mathfrak d\le X}}
 \mu_K(\mathfrak d)e^{-c_\psi N\mathfrak b/(QN\mathfrak d)}.           \tag{3}
$$
Thus the same mollifier multiplies the entire central value after folding its dual in (2).

## Counting primitive directions with large prime factors

Every ideal in (3) is uniquely $(k)\alpha$, where $k\ge1$ is an integer and $\alpha$ is a primitive integral ideal (no rational integer $>1$ divides it as an ideal). Since the prime at three is excluded, $\alpha$ is supported on split primes, using at most one side of each pair. Its class determines the anticyclotomic test; $(k)$ is trivial there. Take its primitive generator in a fixed half-open unit sector. Distinct primitive ideals have distinct rational directions for these representatives. Indeed proportional primitive lattice vectors differ only by sign.

Representatives on the same projective direction modulo $Q'=Q$ or $Q/p$ have planar determinant an integral multiple of $Q'$ in an integral lattice basis. Consequently in $T\le N\alpha<2T$ their arguments are separated by $\gg Q'/T$ if distinct. For each of the two kernels, or **any one coset** of it, their number in the shell is
$$
                           \ll p(1+T/Q').                                \tag{4}
$$
Further, if the ideal norms are all at most $(Q')^{1/2}$, each projective direction contains at most one such primitive ideal for all sufficiently large $p$.

We require a stronger estimate below norm $p^3$. Write $\tau_K$ for the ordinary ideal divisor function. For $z=P^2$ or $P^3$, call an ideal $z$-rough if all its prime ideal factors have norm greater than $z$. Uniformly in a coset of either kernel we claim that
$$
 \sum_{\substack{1<N\beta\le p^3\\\beta\ {\rm primitive},\,z\text{-rough}\\
                  \beta\ {\rm in\ the\ coset}}}
        \frac{\tau_K(\beta)}{\sqrt{N\beta}}
  \ \le\ e^{D_z}-1,\qquad
 D_z=C_n\frac{P}{\log z}\,z^{-1/2+C_0/n}.                              \tag{5}
$$
Here $C_0$ is absolute and $C_n$ may depend on fixed $n$. We give the multiplicative counting argument. On the slab $z^j\le N\beta<z^{j+1}$, $1\le j\le 3P/\log z$, each $\beta$ has at most $j$ prime factors counted with multiplicity. If the slab contains $B$ ideals, select one prime at random from each split conjugate pair involved. The expected number using only the chosen sides is at least $B/2^j$. Retain a selection attaining this. For
$$
                 k=\left\lfloor\frac{nP}{2(j+1)\log z}\right\rfloor
$$
the product of any $k$ retained ideals, including repetitions, is primitive, belongs to the same $k$th-power coset, and has norm at most $p^{n/2}\le(Q')^{1/2}$. Hence there are $O(p)$ different products. Each has at most $kj$ prime factors. Labeling each factor occurrence with one of the $k$ positions bounds the number of ordered factorizations by $k^{kj}$, also for repeated factors. It follows that $B\le(2k)^j(Cp)^{1/k}$. For all sufficiently large fixed $n$, $k\ge2$ throughout the range, $k\le nP/(2j\log z)$, and $1/k\le4(j+1)\log z/(nP)$. We may take $C_0=16$ after increasing $C_n$. Since $\tau_K(\beta)\le2^j$, the contribution of the slab is at most $(D_z/j)^j$; summing and using $j!\le j^j$ proves (5).

For $p^3<N\beta\le X$, the uniform bound (4) on dyadic intervals, and $\tau_K(\beta)\le (N\beta)^{o(1)}$, show that the corresponding sum in (5) is $O_n(p^{-1/2+o(1)})$. Here we discarded the roughness condition and used $X<Q/p$. The $o(1)$ is taken as $p\to\infty$ at fixed $n$. These estimates are valid after translating the coset by any ideal prime to $90p$.

## The low part of the average

For $N\mathfrak b\le X$ all its divisors in $\mathfrak D_y$ occur in (3). Replacing the exponentials by one costs
$$
 \ll (X/Q)\sum_{N\mathfrak b\le X}\tau_K(\mathfrak b)/\sqrt{N\mathfrak b}
 \ll X^{3/2+o(1)}/Q.
$$
Möbius inversion retains precisely the ideals prime to $\mathfrak D_y$. Let $S$ consist of the rational primes dividing $90p$ and the rational primes under $\mathfrak D_y$. The term from $\alpha=1$ is
$$
 \sum_{k\le\sqrt X,\ (k,S)=1}\frac{\chi_K(k)}k
    = c_{y,p}+O\big(X^{-1/(2\log y)}(\log y)^C\big),\quad
 c_{y,p}=L(1,\chi_K)\prod_{\ell\in S}(1-\chi_K(\ell)/\ell)
             \gg(\log y)^{-1}.                                          \tag{6}
$$
For the error, keep the fixed primes of $90$ and $p$ in a base character cutoff. The sums of $\chi_K(j)1_{(j,90p)=1}$ on any interval are $O(1)$ independently of $p$, by the fixed old period and subtraction of the multiples of $p$. Inclusion-exclude the remaining rational primes. For a squarefree divisor $k_0$ of their product, the tail after $\sqrt X$ is $O(\min(X^{-1/2},1/k_0))$. With $u=1/\log y$, sum the majorant $X^{-u/2}k_0^{-1+u}$. Its Euler product is $O((\log y)^C)$ since $\ell^u\le e$. This proves (6), including the old and $p$ Euler factors. The lower bound follows from $L(1,\chi_K)>0$ and the elementary Mertens product bound.

For the remaining primitive $\alpha$ its prime divisors must all have norm greater than $y$. The inner partial sum over the allowed integers $k$ is $O((\log y)^C)$, uniformly for all truncation endpoints: apply the same inclusion-exclusion with the bound $O(1/k_0)$ on partial harmonic sums. By (5) at $z=y=P^3$ the total nontrivial-direction error is $O((\log y)^C(D_y+p^{-1/2+o(1)}))$. For fixed $n$ sufficiently large compared with $C_0$, $D_y=O_n(P^{-1/4})$. Consequently the entire low part equals $c_{y,p}+o(c_{y,p})$, with the same leading term in both kernels.

## The high part and the second smoothness threshold

Put $T_0=Q^{a/2}$ and $M_0=QX(\log Q)^2$. In (3) we may first truncate at $N\mathfrak b\le M_0$ with error smaller than every fixed inverse power of $Q$: prior to regrouping, $N\mathfrak b>M_0$ and $N\mathfrak d\le X$ force $N\mathfrak a>Q(\log Q)^2$, and the complete positive exponential tail absorbs the polynomial number and weights of the divisors.

For $N\alpha>T_0$ bound the divisor sums absolutely by $\tau_K(\mathfrak b)$, sum $1/k$ up to $\sqrt{M_0}$, and use (4) in dyadic intervals. The contribution is
$$
             \ll Q^{o(1)}p\big(T_0^{-1/2}+\sqrt{M_0}/Q'\big).             \tag{7}
$$
Here and below $Q'\ge Q/p$. For all sufficiently large fixed $n$, (7) is $O_n(Q^{-c_1})$ for an absolute $c_1>0$.

Now let $N\alpha\le T_0$. The complementary restriction $N\mathfrak b>X$ puts $k>K_\alpha=(X/N\alpha)^{1/2}\ge Q^{a/4}$. For each squarefree $\mathfrak d$ in (3) set $\mathfrak d_1=(\mathfrak d,\alpha)$, $\mathfrak d_2=\mathfrak d/\mathfrak d_1$. The possibilities for $\mathfrak d_1$ number at most $\tau_K(\alpha)$. After $\mathfrak d_1,\mathfrak d_2$ have been fixed, the remaining divisibility requirement is exactly $\mathfrak d_2\mid(k)$, or equivalently $k_0\mid k$, with $k_0$ the squarefree product of rational primes below $\mathfrak d_2$. This remains correct when the two ideals have prime divisors on opposite sides of a split prime: a repeated rational prime occurs only once in $k_0$. There are at most $3^{\omega(k_0)}$ choices for $\mathfrak d_2$ for any $k_0$, all supported on primes $\ell\le y$ outside $90p$. Any further dependence on $\mathfrak d_1$ and the bound $N\mathfrak d\le X$ only removes terms from this estimate. For each such $\mathfrak d$, partial summation with the monotone exponential weight gives
$$
 \left|\sum_{\substack{K_\alpha<k,\ N\alpha k^2\le M_0\\
                        k_0\mid k,\ (k,90p)=1}}
 \frac{\chi_K(k)}k\exp(-c_\psi N\alpha k^2/(QN\mathfrak d))\right|
 \ll \min(K_\alpha^{-1},k_0^{-1})
 \le K_\alpha^{-u} k_0^{-1+u}.                                         \tag{8}
$$
Indeed one factors $k=k_0j$, and uses the uniformly bounded interval sums of the base character, also when $K_\alpha/k_0<1$. Summing $3^{\omega(k_0)} k_0^{-1+u}$ costs at most $(\log y)^C$. The part left is bounded by
$$
 Q^{-a/(4\log y)}(\log y)^C W_H,\qquad
 W_H=\sum_{\substack{N\alpha\le T_0\\\alpha\ {\rm primitive},\ \alpha\in H}}
                 \tau_K(\alpha)/\sqrt{N\alpha},                         \tag{9}
$$
with the old and $p$ primes still omitted.

To estimate $W_H$ take the *smaller* threshold $z=P^2$. Split $\alpha=\sigma\beta$, putting all primes of norm at most $z$ in $\sigma$. The divisor weight is multiplicative across this decomposition. For each $\sigma$, the primitive $z$-rough $\beta$ is in a single translated coset, so its total weighted sum up to $T_0$ is at most $e^{D_z}+O_n(p^{-1/2+o(1)})$, including the unit ideal if present. On the other hand
$$
 \sum_{\sigma\ z\text{-smooth}}\frac{\tau_K(\sigma)}{\sqrt{N\sigma}}
 \le\prod_{N\mathfrak l\le z}(1-1/\sqrt{N\mathfrak l})^{-2}
 \le\exp(C_K\sqrt z/\log z).
$$
The last bound follows by partial summation from the Chebyshev bound for rational primes, grouping the split and inert prime ideals. In particular $C_K$ does not depend on $n$. Formula (5) gives $D_z=O_n(P^{2C_0/n}/\log P)=o_n(P/\log P)$ for $n>2C_0$. Thus
$$
                  \log W_H\le C_K P/\log P+o_n(P/\log P).
$$
In (9) the negative logarithmic contribution is $-a(n+1)P/(12\log P)$. Choose $n_0$ large enough that $a(n+1)/12>C_K+1$ and all previous bounds hold whenever $n\ge n_0$. This choice precedes taking $p\to\infty$. Equations (7)–(9) make the entire high part $o(c_{y,p})$. With (6), both averages in (3) satisfy $T(H)=c_{y,p}(1+o(1))$. The exact primitive combination in (2) is consequently $2c_{y,p}(1+o(1))$. In particular some $\chi$ in the primitive orbit has nonzero central value.

For completeness, vanishing is constant on this orbit. Normalize the weight-two newform induced from $\psi\chi$. The action of $\operatorname{Gal}(\overline{\mathbf Q}/K)$ sends its coefficients to those for $\psi\chi^\sigma$, since the values of the arithmetic CM character belong to $K$. The Galois-equivariance of vanishing of the critical modular symbol at $1$ gives the assertion (equivalently, Shimura's algebraicity and equivariance of the central critical values after division by the plus period). The cyclotomic field of $p^n$th roots is disjoint from $K$ for $p>3$, so the action reaches every primitive character. For a fixed larger coefficient field the same is true outside its finite ramification set: any nontrivial subfield of the $p$-power cyclotomic field is ramified at $p$. This proves (1). For a finite list apply the same proof individually and take the maximum of the finite thresholds. In particular when the original toric formula contains two central factors, both factors are nonzero at the **same** character with its two prescribed orientations.

## Nonzero finite values of the actual Hankel ratios

Fix an odd $n\ge n_0$ from now on. At inert primes the actual coordinate of the original section $s_{225}$ is $D_C$ and the physical rank-zero coordinate is $D_R$, a unit. The [integral Rubin comparison](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md) compares $D_C^2$ to the primitive signed Rubin function by an Iwasawa unit, with at most Artin inversion. At every character of exact order $p^{2H-1}$ the normalized signed Coates–Wiles factor is nonzero and this very branch interpolates the primitive central value. The comparison retains the full old lines and the [wild toric local factors](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md). Thus (1) makes $(D_C/D_R)(\zeta-1)\ne0$ for every primitive $p^n$th root of unity $\zeta$. The other degree-ninety denominator $D_B$ is also a unit, so it gives the same nonvanishing. Any fixed old smoothing factor used in taking the spherical or seven-cutoff frame in the cited comparison is a unit on this branch outside the same fixed finite exceptions.

At split primes one can also read the [original Hamilton square](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md): its factors are $\psi_{225}\chi$ and $\psi_{400}\chi^{-1}$. The old primes remain fixed; the product of the two primitive Gauss factors and both unit-root factors is nonzero. Both CM characters have positive sign in the split tower. Applying (1) to the two primitive characters separately gives the two nonzero factors in this pairing. More generally, when applying the preceding proof to a fixed elliptic CM twist, use the rational support of its own primitive old conductor in place of that of $90$, throughout (2), (3), (6), (8). The prime ramified in $K$ belongs to that support because the restriction of the finite character to the rational local units at three is ramified. Its rational scalar character away from those primes is still $\chi_K$.

For the *Hankel* ratio itself the ordinary numerator is the units-only Amice transform of the section $U$ and its denominator is the corresponding physical rank-zero unit for $V$. We verify nonvanishing of the numerator at finite characters, which requires more than equality of orders at the origin. Write $Z_U(T)=\int_{\mathbf Z_p^\times}(1+T)^{\log\langle x\rangle/\log(1+p)}d\mu_U(x)$ for the marked numerator. At positive $m=(p-1)t$, and $T_m=(1+p)^m-1$, one has
$$
 Z_U(T_m)=\Omega_p^m h_m(U)+O(p^m),\qquad h_m(U)=m![z^m]U.
$$
This follows by separating the inner ball in the integral measure. The [primitive Hermite square and ordinary interpolation, (5)](../notes/2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md) give
$$
 A(v^t-1)=c_p B^m E_p(m)\big(\Omega_p^m h_m(U)\big)^2,
 \qquad E_p(m)=(1-\psi_m(\mathfrak p)/p)(1-\psi_m^{-1}(\bar{\mathfrak p})).
                                                                         \tag{10}
$$
Here $B=bN(\mathfrak f_\psi)$ in the scalar convention of (5) there, $c_p=a\Omega_p/6\ne0$, and $a,b$ are fixed nonzero algebraic scale factors. All primes where $B$ fails to be a unit are omitted. The retained Néron period is the same on the two sides. In the [ordinary ray computation, (4)](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md), $v\in1+p\mathbf Z_p$ generates the principal units. Hence $b_p=\log(v)/((p-1)\log(1+p))\in\mathbf Z_p^\times$. Put $[b_p]T=(1+T)^{b_p}-1$. In (10) both terms subtracted from one have valuation $m$.

Consider the meromorphic function on the open unit disk
$$
                M(T)=A([b_p]T)/(c_p Z_U(T)^2).
$$
The denominator is a nonzero analytic function, by the [native Hankel comparison](../notes/2026-12-10-the-integer-numerator-ideal-of-the-original-hankel-minors-at-all-primes-and-both-native-reductions.md). Its zeros at the origin are initially allowed. For every $s\in\mathbf Z_p$ take positive $t_j\to s$ $p$-adically with $t_j\to\infty$ in the real topology and divisible by the finite residue order of $B$. This is possible by CRT. Then the Teichmüller part of $B^{(p-1)t_j}$ disappears, $E_p((p-1)t_j)\to1$, and the inner-ball discrepancy tends to zero. Near $s=0$ the resulting identity of analytic functions of $T=(1+p)^{(p-1)s}-1$ reads, in meromorphic form,
$$
                 M(T)=\exp\!\left(\frac{\log_p B}{\log(1+p)}
                                      \log(1+T)\right).                 \tag{11}
$$
Indeed the limits give the identity after multiplying by $Z_U^2$, first on infinitely many parameters accumulating at zero and then in its analytic germ. In particular $M(0)=1$ after removal of the apparent singularity. We do not assume that the exponent on the right lies in $\mathbf Z_p$ or use that exponential at a torsion point. Instead $M([p]T)=M(T)^p$ is true in the germ by (11), and on the full disk by clearing both analytic denominators and the identity theorem for power series. For a $p$-power root $\zeta$, iteration sends $\zeta-1$ to zero. Since $M$ is regular of value one there, the meromorphic identity forces $M$ to be regular and nonzero at $\zeta-1$ itself. Thus the zero order of $A([b_p]T)$ at any such point is exactly twice that of $Z_U(T)$. The primitive split Katz interpolation uses $\psi\chi$ with the actual inverse local orientations; its ramified epsilon factors are nonzero. Since $[b_p]$ permutes the exact-order points, (1) and (10)–(11) prove nonvanishing of the physical $Z_U/Z_V$ at the entire chosen layer. Positive weights in (10) never replaced a finite-character interpolation by a formal omission of the inner ball.

A nonzero primitive value at depth $n$ implies that the true mass vector on $\mathbf Z/p^n$ is nonzero by finite Fourier evaluation. Hence under the infinite usual-primary hypothesis the first active depth $h(p)$ for either physical measure satisfies $1\le h(p)\le n$. For example, the [simultaneous-disk bound](../notes/2026-12-10-simultaneous-active-disks-in-the-full-determinantal-ideal-of-the-ordinary-and-signed-hankel-ratios.md) gives
$$
 \limsup_{m\to\infty}v_{\mathfrak p}J_m(L)/m^2
 \ \le\big(p^{h(p)-1}\tau+v_p((p^{h(p)-1})!)\big)/s_p,\qquad
 \tau=1+v_pL,
$$
where $s_p$ is the number of actually active parents at the first such depth. No lower estimate for that number is needed for (1).

There is a further integral consequence at inert primes. Write $n=2H-1$. The [projective height of the original theta quotient, (1)](../notes/2026-12-10-heights-of-the-primitive-torsion-values-of-the-original-theta-quotient.md) bounds the absolute height of the nonzero $F(\zeta-1)=(D_C/D_B)(\zeta-1)\in K(\zeta)$ by
$$
             \tfrac12(H-1)\log p+\tfrac34\log(p+1)
                     +\eta H\log p+O_{\eta,C,B}(1).
$$
There is only one place over $p$ in $K(\zeta)$, since $K_p$ is unramified quadratic and the cyclotomic factor is totally ramified of its full global degree. Thus $v_p(F(\zeta-1))\log p\le h_{\rm abs}(1/F(\zeta-1))=h_{\rm abs}(F(\zeta-1))$ for the integral value. In the true two-jet quotient $\mathcal B_n=\mathcal O[X]/(X^{p^n}-1)^2$ its first nonzero $p$-digit $\kappa_n$ is at most this valuation by integral evaluation. Changing from $D_B$ to $D_R$ preserves $\kappa_n$ by multiplication by an Iwasawa unit. It follows that $\kappa_n$ is bounded by a constant depending only on this fixed $n$. The [integrally corrected raw-layer formula](../notes/2026-12-10-the-active-children-of-the-physical-hankel-measure-from-one-integrally-corrected-theta-layer.md) consequently computes the first nonzero two-jet digit at depth $n$ from one raw quaternionic level of index bounded independently of $p$: one may take any index at least $\lfloor(n+1)/2\rfloor+\kappa_n+1$. This conclusion concerns the digit at the fixed depth $n$; the projection from there to a shorter quotient can increase the common divisibility. The nonzero finite values leave open which study primes have nonzero first derivative at the augmentation and hence a finite entire usual primary group.


## 补证：Tame central values exclude large split primes from every original Hankel ideal

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-split-prime-support-of-the-original-hankel-ideals-from-tame-central-values.md)。以下保留全部证明正文。

# The split prime support of the original Hankel ideals from tame central values

Let $J_m(L)$ be the original numerator ideal of all the nonzero minors with entries $R_{L(x+y)}/(x+y)^2$, $x+y\ge2m$, $90\mid L$. Here $R_i=h_i(U)/h_i(V)$ uses the scalar-five target for $E_{225}$ and the normalized physical reference for $E_{5625}$. Keep the fixed coefficient field and normalization set of [the common-support estimate](../notes/2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md). There is an absolute $\epsilon>0$ (one can use $10^{-5}$) such that, at every sufficiently large good split prime $q$, putting $g=\gcd(L,q-1)$, we have
$$
             g\le q^\epsilon\quad\Longrightarrow\quad
             v_{\mathfrak q}J_m(L)=0\quad\hbox{for every }m\ge1.       \tag{1}
$$
This is an exact characteristic-zero exclusion. It does not require a unit test on the reduction of a low Hermite coefficient. It gives a polynomial bound in $L$ on the entire split part of the quadratic capacity of these same ideals.

## The subgroup allowed by the stride

Let $K=\mathbf Q(\sqrt{-3})$, put $D=(q-1)/g$ and let $G$ be the group of tame anticyclotomic characters at $q$ generated by the $g$th power of the residue character of the quotient of the two ordinary CM avatars. On split local units $(x,y)$ the latter is the Teichmüller character of $x/y$, up to inverting all labels. The exponent $g$ is divisible by six, so the local character kills the images of the global units and of the old angular factors. Class number one gives the associated characters on prime-to-$q$ ideals by using generators. In particular $|G|=D$ and its kernel on generators modulo $q$ consists of at most $g$ rational projective directions. A fixed translate also consists of at most $g$ such directions. Every nontrivial member has conductor $(q)$.

For $\psi=\psi_{225}$ every nontrivial $\theta\in G$ gives root number $+1$. At the split $q$ the two primitive Gauss factors are for inverse unit characters and their normalized product is the value on $-1$, which is one for these six-divisible exponents. The unitary unramified uniformizer factors in the two degree-one factors have product one. At $2,5$ the unramified anticyclotomic twists are trivial on rational uniformizers and at $3$ the image of the uniformizer $\delta$ at $q$ is $-1$ in the ratio coordinate. It is killed by these characters. The sign therefore remains the positive sign at the center for the original curve. The same statement holds for $\psi_{5625}$, whose nonzero central value is part of the [original two binary axes](../notes/2026-12-08-the-two-positive-binary-axes-for-the-rank-two-curves-with-coefficients-minus-200-and-225.md). Adding a purely wild character in this split tower preserves the sign by the same local calculation.

We first prove that for $g\le q^\epsilon$ at least one nontrivial $\theta\in G$ satisfies
$$
                              L(1,\psi\theta)\ne0.                     \tag{2}
$$
We give the parameter estimates because the projective kernel can grow with $q$ and a fixed-prime vertical nonvanishing theorem alone does not give (2).

## The tame average at conductor $q$

Put $P=\log q$, $a=1/16$, $X=q^a$ and $y=P^3$. Use the truncated squarefree mollifier
$$
 M(\theta)=\sum_{\mathfrak d\mid\mathfrak D_y,\ N\mathfrak d\le X}
        \mu_K(\mathfrak d)\psi(\mathfrak d)\theta(\mathfrak d)/N\mathfrak d,
$$
where $\mathfrak D_y$ contains every prime ideal of norm at most $y$ away from $90q$. For $\theta\ne1$ the exact folded central sum is $2\sum\psi(\mathfrak a)\theta(\mathfrak a)(N\mathfrak a)^{-1}e^{-c_\psi N\mathfrak a/q}$, omitting $90q$ and using $c_\psi=2\pi/\sqrt{|D_K|N(\mathfrak f_\psi)}$. Both halves of the weight-two Fricke integral agree by the sign. In the average with denominator $D$, first take this expression at all characters including a temporary value at the identity. Removing that one term, after multiplication by its mollifier, costs
$$
                     O\big(D^{-1}q^{1/2+o(1)}X^{1/2+o(1)}\big)=o(q^{-c})
                                                                         \tag{3}
$$
for some $c>0$. This follows by bounding both sums absolutely and uses $g\le q^\epsilon$. Thus the half-average is the ideal sum (3) of [the fixed-positive-layer argument](../notes/2026-12-10-a-fixed-positive-sign-anticyclotomic-layer-as-the-study-prime-varies.md), now with one kernel $H=\ker G$ and $Q=Q'=q$. No primitive-character divisor expansion is required.

We record the counts used in this specialization. All ideals prime to $90q$ have a unique expression $(k)\alpha$ with $k$ a positive integer and $\alpha$ primitive. A fixed coset restricts these primitive ideals to
$$
                    O\big(g(1+T/q)\big)
$$
in the norm range $T\le N\alpha<2T$: the planar determinant of distinct primitive vectors on one projective direction is nonzero and divisible by $q$. For a smoothness threshold $z$ equal to $y=P^3$ or $bP^2$ with constant $0<b<1$ to be fixed, the weighted sum $\sum\tau_K(\beta)/\sqrt{N\beta}$ over nonunit primitive $z$-rough ideals of norm at most $q^{3\epsilon}$ in any one coset is bounded by
$$
      e^{D_z}-1,\qquad
      D_z=C\,\frac{P}{\log z}\,z^{-1/2+16\epsilon}.                    \tag{4}
$$
Indeed in the slab $z^j\le N\beta<z^{j+1}$ choose one side of each split conjugate pair to retain at least $2^{-j}$ of the ideals. They have at most $j$ prime factors, counted with multiplicity. Products of $k=\lfloor P/(2(j+1)\log z)\rfloor$ retained ideals stay primitive, are in one power coset and have norm at most $q^{1/2}$. No projective direction modulo $q$ contains two distinct such ideals. At most $g$ products are possible and each admits at most $k^{kj}$ ordered factorizations. Since $j\le3\epsilon P/\log z$, $k\ge2$ for large $q$, $1/k\le4(j+1)\log z/P$ and $g^{1/k}\le z^{8\epsilon j}$. Multiplying the resulting slab count by $2^j z^{-j/2}$ proves (4) by summing $(D_z/j)^j$. Between $q^{3\epsilon}$ and $X$, the dyadic determinant count and the ordinary divisor bound give a further $O(q^{-\epsilon/2+o(1)})$ even without roughness. All estimates are uniform in the translate.

For $N\mathfrak b\le X$ in the regrouped sum $\mathfrak b=\mathfrak a\mathfrak d$, replace the exponentials by one at cost $X^{3/2+o(1)}/q$. The remaining Möbius sum retains precisely $(\mathfrak b,\mathfrak D_y)=1$. For $\alpha=1$ the rational scalar has character $\chi_K(k)/k$. Its contribution is
$$
 c_{y,q}=L(1,\chi_K)\prod_{\ell\in S}(1-\chi_K(\ell)/\ell)
              +O\big(X^{-1/(2\log y)}(\log y)^C\big),
$$
where $S$ consists of the rational primes below $\mathfrak D_y$ and those dividing $90q$. The main term is $\gg1/\log y$. Indeed the partial sums of $\chi_K(k)1_{(k,90q)=1}$ are uniformly bounded independently of $q$. For each rational squarefree divisor $k_0$ of the small-prime support use the bound $\min(1/k_0,1/\sqrt X)\le X^{-1/(2\log y)}k_0^{-1+1/\log y}$ on the omitted harmonic tail and sum its Euler product. For nonunit $\alpha$ the remaining partial rational harmonic sum is $O((\log y)^C)$ by the same inclusion-exclusion. Estimate (4) at $y$, with $D_y=O(P^{-1/4})$, makes its entire contribution $o(1/\log y)$.

For the high part truncate $N\mathfrak b$ at $M_0=qX(\log q)^2$ at a superpolynomially small cost by the exponential on $\mathfrak a$. For $N\alpha>T_0=q^{a/2}$ the absolute dyadic sum is $O(q^{o(1)} g(T_0^{-1/2}+\sqrt{M_0}/q))$, a negative power of $q$. For $N\alpha\le T_0$, put $K_\alpha=\sqrt{X/N\alpha}\ge q^{a/4}$. In a fixed divisor $\mathfrak d$ assign to $\mathfrak d_1$ all its primes dividing $\alpha$. The remainder $\mathfrak d_2$ must divide $(k)$, which means $k_0\mid k$ for the squarefree product of its underlying rational primes. For fixed $k_0$ there are at most $3^{\omega(k_0)}$ choices for $\mathfrak d_2$, and at most $\tau_K(\alpha)$ choices for $\mathfrak d_1$. After fixing the divisor, summing over $k>K_\alpha$ with the monotone exponential and the old and $q$ cutoffs costs $O(\min(1/K_\alpha,1/k_0))$. The Euler product with exponent $-1+1/\log y$ therefore gives the high-part bound
$$
 q^{-a/(4\log y)}(\log y)^C
    \sum_{\substack{N\alpha\le T_0\\\alpha\ {\rm primitive},\alpha\in H}}
           \tau_K(\alpha)/\sqrt{N\alpha}.                              \tag{5}
$$
In the last sum split off the part $\sigma$ supported on primes of norm at most $z=bP^2$. The remainder is $z$-rough in a single translated coset. By (4) and the dyadic estimate beyond $q^{3\epsilon}$ its weighted sum including the unit is $\le e^{D_z}+O(q^{-\epsilon/2+o(1)})$, with $D_z=O_b(P^{32\epsilon}/\log P)=o(P/\log P)$. The full weighted smooth part is at most $\prod_{N\mathfrak l\le z}(1-1/\sqrt{N\mathfrak l})^{-2}\le\exp(C_K\sqrt z/\log z)$. Choose the fixed $b$ sufficiently small that this last logarithm is at most $aP/(24\log P)$ for large $q$. This choice retains (4). The factor in (5) contributes $-aP/(12\log P)$ to the logarithm. Consequently (5) is $o(1/\log y)$, uniformly over all $g\le q^\epsilon$. The mean of $M(\theta)L(1,\psi\theta)$ on the nonidentity characters, with denominator $D$, is twice the positive main term above times $1+o(1)$. This proves (2).

## Both original ordinary sections on the same tame component

Choose $\theta$ as in (2), and a multiple $i$ of $g$ giving its tame exponent, reversing the chosen Artin label if necessary. For $W=U,V$ let $Z_{W,i}(T)$ denote its original ordinary measure restricted to $\mathbf Z_q^\times$, multiplied there by $\omega(x)^i$, with principal coordinate $\log\langle x\rangle/\log(1+q)$. Here $\omega$ denotes Teichmüller lift at the rational split component. For $m>0$ congruent to $i$ modulo $q-1$ we have $6\mid m$; at $T_m=(1+q)^m-1$ its value is $\Omega_q^m h_m(W)+O(q^m)$. An overall fixed unit from normalizing $V$ is kept in its period constant. The two measures use the same scalar-five parameter, as in [the common reference and target](../notes/2026-12-10-the-common-divisor-in-a-multiplicative-interval-of-the-actual-rank-zero-reference-derivatives.md).

The Katz branch for $W$ is twisted by the finite character $\theta$. Indeed the two avatars for that curve have quotient on split local units $x/y$ in the same embedding (or the common inverse). Their old finite factors have order dividing six. Raising to $m\equiv i\bmod(q-1)$ and $6\mid i$ removes the old factors, the residual character is $\theta$, and the principal part is the $m$th power of the same principal anticyclotomic coordinate. Thus the [absolute primitive square](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md), with the original opposite quinary character and high ternary mark of the reference, and the [ordinary primitive moment formula](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md) give the analogue of (10) of the fixed-layer proof. More explicitly, at positive $m\equiv i\bmod(q-1)$ use the two-variable unit measure evaluated at the avatars of $\psi_{W,m}=\psi_W(\psi_W/\bar\psi_W)^m$. The algebraic Hecke character has its original conductor at the finite bad places, and remains unramified at $q$ before $q$-adic continuation; hence both subtracted terms in the two Euler factors at this algebraic specialization have valuation $m$. Decomposing its avatar into the fixed $\theta$ and the principal $m$th power is precisely specialization in the indicated tame component of that same unit measure. The anticyclotomic principal parameter changes $T$ by $[b_q]T=(1+T)^{b_q}-1$ with $b_q\in\mathbf Z_q^\times$, since the ratio coordinate on the principal units is onto. The scale factors have the form $c_W B_W^m$ with $c_W\ne0$ and $B_W$ a fixed algebraic unit at the chosen good place.

This gives the following precise transfer at the center and on the wild characters. Take positive $m\equiv i$ modulo a common multiple of $q-1$ and the residue order of $B_W$, with $m$ tending to a specified element of $\mathbf Z_q$ and to infinity at the real place. The fixed residue order is prime to $q$, so such sequences exist. The Teichmüller part of $B_W^m$ is then fixed, the two Euler factors tend to one and the inner-ball error goes to zero. Up to the fixed nonzero scalar absorbing that Teichmüller value, the analytic germs at zero satisfy
$$
       A_{W,\theta}([b_q]T)
       = Z_{W,i}(T)^2
            \exp\left(\frac{\log_q B_W}{\log(1+q)}\log(1+T)\right).
                                                                         \tag{6}
$$
Here the genuine primitive Katz evaluation at a ramified finite character uses its nonzero epsilon factor; the unramified algebraic-weight Euler factors were used only in passing to this identity. This distinction keeps the local conductor transition intact. Equality of germs follows from convergence on the accumulating ordinary parameters before dividing by any value of a section.

By (2), $A_{U,\theta}(0)\ne0$, and hence $Z_{U,i}(0)\ne0$. The reference $A_{V,\theta}$ is not the zero series: for this fixed $q$ the twists by $\theta$ and all sufficiently deep purely wild characters have positive sign and nonzero primitive central value by [Jia, Theorem 1](https://arxiv.org/pdf/2412.05867). They are characters in the tower of all $q$-power-conductor ring class fields, including its finite tame group. Their Katz factors are nonzero. Thus (6) implies $Z_{V,i}$ is also not identically zero. It can vanish at the center. No common nonvanishing central value or unit in this reference slot has been assumed.

## Transfer to every size of the same integer grid

Write $e=(q-1)/g$. For $L$ fixed and a specified $m$-by-$m$ witness, choose a step $e q^v$, with $v$ sufficiently large that in a small closed principal neighborhood of zero $Z_{V,i}$ has no zero except possibly zero. Enlarge $v$ if necessary to put every nonzero limiting offset of this matrix inside that neighborhood. Choose successive positive central sums $c\to0$ $q$-adically, $c\to\infty$ at the real place, with $Lc\equiv i\bmod(q-1)$ and $c> (m-1)e q^v+2m$. This is possible by CRT since $\gcd(L,q-1)=g$, $g\mid i$ and $q\nmid e$. Use row and column lists whose sums are $c+(j+k-m+1)e q^v$ for $0\le j,k<m$. They may be taken increasing and nonnegative, for example rows $j e q^v$ and columns $c-(m-1)e q^v+k e q^v$.

All the positive weights in this matrix stay in residue class $i$. For every nonzero offset the principal coordinate tends to the fixed nonzero point $(1+q)^{L(j+k-m+1)e q^v}-1$. At that point the reference value is nonzero. Its actual raw value differs after multiplication by $\Omega_q^{L(c+(j+k-m+1)e q^v)}$ by a term of valuation at least the weight. This tends to infinity with $c$ in the real ordering. The same inner-ball estimate for the target implies that each normalized off-antidiagonal ratio, including its inverse-square sum factor, has bounded absolute $q$-adic norm. The period powers cancel in each ratio. At the center the unit-restricted target tends to $Z_{U,i}(0)\ne0$. If the unit-restricted reference has a zero of order $d$ at zero, its valuation there along this sequence is $d\,v_q(c)+O_{q,L}(1)$, also valid for $d=0$. Since $Lc$ dominates $v_q(c)$, the raw reference is nonzero and has the same valuation for all sufficiently large $c$. After division by $c^2$ the central term consequently has valuation $-(d+2)v_q(c)+O_{q,L}(1)$. These terms occur in disjoint rows and columns. The antidiagonal term of the determinant is the unique term of least valuation for sufficiently large $v_q(c)$; any other permutation uses fewer central terms. This produces a negative valuation for the determinant of a true admissible minor in each size. Its numerator has valuation zero, proving (1).

Finally put
$$
 C_{\rm split}^{\rm sup}(L)=\limsup_{m\to\infty}
 \frac1{[F:\mathbf Q]m^2}\sum_{\mathfrak q\mid q,\ q\ {\rm split\ in}\ K,\ q\notin S}
              v_{\mathfrak q}(J_m(L))\, f_{\mathfrak q}\log q .
$$
The fixed global support theorem makes the sum finite simultaneously in all $m$. By (1) a supporting sufficiently large $q$ satisfies $q<g^{1/\epsilon}$. For $e=(q-1)/g$, multiplying all row and column indices by $e$ gives an admissible subfamily of the original tail, whose entries are $e^{-2}$ times the entries at native stride $Le$. Since $q\nmid e$, its determinantal numerator valuations are unchanged: $v_{\mathfrak q}J_m(L)\le v_{\mathfrak q}J_m(Le)$, and $1+v_q(Le)=1+v_q L$. By the fixed nonzero layer and the simultaneous-disk bound its local quadratic coefficient is at most $q^{n_0'-1}(2+v_q L)$ for one absolute odd $n_0'$; a finite usual primary group already gives zero. The finitely many remaining good split primes have constants times $1+v_q L$ by the original cyclotomic-pole estimate at a fixed available character. In each $g\mid L$ group the [common-support estimate, (2) and its proof](../notes/2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md) gives total log weight $O(g\log(2g))$. Therefore
$$
 C_{\rm split}^{\rm sup}(L)
   \ll (1+\log(2L))\sum_{g\mid L}g^{1+(n_0'-1)/\epsilon}\log(2g).
                                                                         \tag{7}
$$
All original finite-place markings can be included, since the tame and principal arguments use either marked embedding and the exceptional set is fixed. Formula (7) gives a fixed power of $L$ for the split contribution to the original ideal, without a potentially exponential factor from individual large divisors of an $h_{c_0g}$. It leaves the inert contribution and the much smaller global upper bound required by the shifted-prime divisor criterion open.


## 补证：One finite torus quotient retaining all physical signed faces

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-single-finite-torus-quotient-for-the-physical-character-values-at-several-inert-primes.md)。以下保留全部证明正文。

# A single finite torus quotient for the physical character values at several inert primes

Take $C=s_{225}$ and the normalized degree-ninety reference $V=a_{5625}/a_{5625}(0)$. For a finite nonempty set of the sufficiently large good inert study primes put
$$
 N=\prod_{p\in P}p^{h_p},\quad e_p=2h_p-1,\quad
 M=\prod_{p\in P}p^{e_p},\quad m_p=p^{e_p},\qquad h_p\ge1 .
$$
Use the actual integral norm-$N^2$ shell $\mathcal V_N$ modulo twelve left units, and its signed level-$180$ evaluations $w_{A,B}(Q/N)$ for $A,B\in\{C,V\}$. The origin values are $C(0)=0$, $V(0)=1$. These are the two different old tensors in [the common conic denominator and simultaneous physical quotient](../notes/2026-12-10-a-common-denominator-for-every-conic-angle-and-simultaneous-approximants-to-the-original-hankel-entries.md). Their values are in $K=\mathbf Q(\sqrt{-3})$, integral outside a fixed old set, uniformly bounded at infinity. We keep this coefficient field.

### The integer polynomials and all the missing components

At each $p\mid N$ the right kernel of $Q$ at modulus $p^{2h_p}$ has slope
$\theta=\theta_{0,p}\epsilon_p g_p^{j_p}$ with $\epsilon_p\in\mu_{p+1}$, $j_p\bmod m_p$, $\theta_{0,p}$ a Teichmüller element of norm $-1$, and $g_p=(1+p\sqrt{-3})/(1-p\sqrt{-3})$. Changing the choice of $\theta_{0,p}$ changes only $\epsilon_p$. Define $0\le t_Q<M$ by $t_Q\equiv-j_p(Q)\pmod {m_p}$ at every study prime. Set
$$
 A(X)=\sum_{Q\in\mathcal V_N} w_{C,V}(Q/N)X^{t_Q},\qquad
 B(X)=\sum_{Q\in\mathcal V_N} w_{V,V}(Q/N)X^{t_Q}.                 \tag{1}
$$
The sign of the exponent keeps the target in the first slot of the bilinear graph. In particular on a single prime the target coordinate appears at $X$, not $X^{-1}$. The fixed old denominator can be cleared on both polynomials if desired. Their individual coefficient $\ell^1$-norms at both embeddings are $O_{C,V}(N^2\prod_{p\mid N}(1+1/p))$, and their degrees are below $M$.

Define the monic integer polynomial
$$
 U_N(X)=\prod_{\substack{d\mid M\\
               \text{some }p\mid d\text{ has }2\mid v_p(d)}}
                    \Phi_d(X).
$$
Then $A_0=A/U_N,\ B_0=B/U_N$ are polynomials over the same old integer ring. They satisfy
$$
 \deg A_0,\deg B_0 <\prod_{p\mid N}\frac{p^{2h_p}+p}{p+1},\qquad
 A_0(1)=0,\qquad B_0(1)=(-1)^{\sum h_p}\prod_{p\mid N}(p+1).       \tag{2}
$$
Here the degree inequality includes the zero numerator. The logarithmic Mahler measures of the nonzero polynomials at each complex place are unchanged by the division and are at most $\log|\mathcal V_N|+O_{C,V}(1)$. Coefficientwise $\ell^1$ bounds before division do not require bounding individual coefficients of these cyclotomic quotients.

We prove the *mixed*-conductor divisibilities. On one $p$-shell, first leave all $p+1$ tame labels unaveraged. For any old input tensor $A'\otimes B'$ the slope function is the bilinear graph $p^{-h}\sum_x A'(x/p^h)B'(\theta x/p^h)$, times $(-1)^h$ for the signed level action. For arbitrary old tensors use linearity. The full norm-one group acts by rigidified transport in the second slot. On the order-$p^a$ stratum of the finite grid ($1\le a\le h$), its principal generator raised to $p^{a-1}$ acts on the fibers by primitive $p^a$th roots. This is the physical half-Weil pairing with the unit norm of the primitive coordinate on that stratum, as in [the complete finite-flat spectrum, proof of (4)](../notes/2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md). Evaluating a smaller stratum in the larger grid gives the same transport, since the argument $x/p^h$ is the same marked torsion point. Every eigenvalue of the principal generator on this stratum therefore has exact order $p^{2a-1}$. At the origin its eigenvalue is one. This proof concerns the principal action before projecting onto any tame eigenspace. Consequently every slope character of exact principal order $p^{2i}$ for $1\le i<h$ is absent, for **all** tame characters.

Identify the set of slopes modulo $p^k$ with the isotropic projective lines of the Hermitian form on the fixed integral rank-two module at this level. Each such line has its first coordinate a unit, because the norm of a nonzero residue-field coordinate at an inert prime is nonzero. The filtration of this boundary set first records the $p+1$ directions modulo $p$, then the principal digits. For a function on the slopes modulo $p^{2h}$, absence of the complete stratum of principal order $p^{2i}$ is equivalent to equality of its two conditional averages at levels $p^{2i}$ and $p^{2i+1}$ (inflating the coarser average to compare them). Indeed the quotient of these two finite-dimensional function spaces consists exactly of the characters of that order with arbitrary tame part. Averages here are arithmetic means on the finite fibers in characteristic zero. This description is invariant under any permutation preserving the reduction maps and the equal fiber sizes.

Fix now all the kernel lines at the other primes, including their tame coordinates. Their unique primitive right factor $Q'$ up to left units has norm $(N/p^h)^2$. As $Q_p$ ranges through the primitive $p^{2h}$ shell, $Q=Q_pQ'$ ranges precisely once over the remaining vertices. This is the same coprime kernel factorization as [the simultaneous conic formula (2)](../notes/2026-12-10-simultaneous-local-tangents-of-one-global-marked-conic-point-and-the-split-place-height-bound.md), choosing the other primes as the right factor. The input tensor at $p$ is then replaced by the fixed old translate through $Q'/(N/p^h)$, as follows from the signed pullback law. The map from the kernel of $Q_p$ to that of $Q$ is projective multiplication by $Q'^{-1}$ at $p$. The matrix is integral and invertible there and preserves the form up to a unit. It therefore gives bijections of the isotropic projective lines at *every* precision, commuting with all reduction maps. It preserves the missing full strata just identified, even though it can change individual characters. The result holds for every fixed choice of the other lines. Averaging the tame labels and taking any characters whatsoever in the other variables still gives zero on each of the missing $p$ strata.

By the Chinese remainder theorem a character of the cyclic label group of order $d\mid M$ has exact local principal order $p^{v_p(d)}$. Hence its evaluation in (1) vanishes at every root of $U_N$, jointly in all components. Monic polynomial division is integral, also when two distinct cyclotomic factors have nonunit resultant: after all their distinct characteristic-zero roots are known to be zeros, division by their single monic product leaves integral coefficients and zero remainder. The number of roots retained is the product of $1+\sum_{i=1}^{h_p}\varphi(p^{2i-1})=(p^{2h_p}+p)/(p+1)$. Further $U_N(1)=\prod p^{h_p-1}$ since cyclotomic factors of non-prime-power index have value one at $1$. The whole evaluation functional is an eigenvector for every primitive even sphere, with eigenvalues $c_{p,h}=(-p)^h(1+1/p)$, as verified in the common denominator source independently of the two input tensors. Thus $A(1)=0$ and $B(1)=\prod c_{p,h_p}$. These give (2).

The multivariate signed lattice also gives a coefficient bound after division. Form $\mathcal A,\mathcal B$ from (1) using the separate variables $X_p$ and representatives $0\le (-j_p\bmod m_p)<m_p$ in each exponent. For a fixed coefficient in *all other variables*, both univariate polynomials are divisible by $P_{p,h}(X_p)=\prod_{i<h}\Phi_{p^{2i}}(X_p)$ by the conditional argument above. Dividing successively by these monic products therefore gives integral $\mathcal A^\sharp,\mathcal B^\sharp$ with degree in $X_p$ less than $\deg\Psi_{p,h}$. Divisions in other variables preserve the conditions by polynomial identities over the coefficient field. In the original signed finite tensor lattice the equations are
$
    (\mathcal A,\mathcal B)=
        \left(\prod_{p\in P}P_{p,h_p}(X_p)\right)
                      (\mathcal A^\sharp,\mathcal B^\sharp).
$
These hold for the polynomial representatives themselves. The logarithm of the maximum of one and their two post-division coefficient $\ell^1$-norms is
$
 \ll_{C,V}\log(2|\mathcal V_N|)
                  +\sum_{p\mid N}(h_p-1)^2\log(2p).                 \tag{2a}
$
Indeed in degree below $m_p$ division by $\Phi_{p^{2i}}$ uses the truncated series $(1-X_p^{p^{2i-1}})\sum_{a\ge0}X_p^{a p^{2i}}$. Its relevant $\ell^1$-norm is at most $2(1+m_p/p^{2i})$. Multiply these bounds over $i<h_p$, noting $\sum_{i<h_p}(2h_p-1-2i)=(h_p-1)^2$, and use the original coefficient norm from (1). For bounded shell depths (2a) is $O_{C,V,\max h_p}(\log(2N))$. This polynomial coefficient estimate is stronger than a Mahler-measure estimate for the separate variables. If a single-variable representative with this coefficient bound is desired, substitute $X_p=X^{v_p^*}$ with $v_p^*=1\bmod m_p$, $v_p^*=0\bmod M/m_p$, and reduce exponents modulo $M$. The coefficient $\ell^1$-norm cannot increase. At every simultaneous character with only retained local orders the quotient of these two specialized polynomials gives the original finite quotient wherever its reference value is nonzero. This representative has degree below $M$; the better univariate degree in (2) was obtained by the other division.

### The physical quotients on the one-prime faces

Write $G_N=A_0/B_0$. For a given $p\in P$ let $h=h_p$ and $\Psi_{p,h}(X)=(X-1)\prod_{a=1}^h\Phi_{p^{2a-1}}(X)$. For every primitive root of order $p^{2a-1}$, $1\le a\le h$, and also at $1$, there is the exact equality
$$
                    G_N(\zeta)=F_p(\zeta-1),                         \tag{3}
$$
where $F_p=D_C/D_V$ is the bounded *physical* angular quotient used to read the original Hankel entries. Fix the corresponding embedding in $\overline{\mathbf Q}_p$. The denominator $B_0(\zeta)$ is nonzero on those roots. To see this, reverse the order of the right factors and now fix the $p$-kernel. The remaining left spheres act on the whole old evaluation by $\prod_{q\ne p}c_{q,h_q}$. Hence the two sums at a root of order dividing $m_p$ are this same constant times $(-1)^h b_h^{C,V}(\zeta^{-1})$ and $(-1)^h b_h^{V,V}(\zeta^{-1})$. The genuine all-depth bilinear formula gives $b_h^{C,V}(\tau)=F_p(\tau^{-1}-1)b_h^{V,V}(\tau)$. The reference has a nonzero component at each retained eigenvalue by its integral unit coordinate. These identities are [the complete bounded rows and signed division (4)–(5)](../notes/2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md), with the cyclic unit frame replaced in both factors by the same invertible reference coordinate. None of the factors of $U_N$ vanishes on this face at a retained root. This proves (3) without any logarithmic approximation.

There is a simultaneous integral version. Put $c_p=\sum_{q\ne p}v_p(q+1)$. If $c_p=0$, $B_0(1)$ is a $p$-unit and $G_N(1+Y)$ is in $\mathcal O_{K,p}[[Y]]$. Equations (2)–(3) and distinguished division yield
$$
       G_N(1+Y)-F_p(Y)\in
                        \Psi_{p,h}(1+Y)\mathcal O_{K,p}[[Y]].         \tag{4}
$$
It is possible to arrange the condition simultaneously, for instance for all the sufficiently large good inert primes in $[Z,2Z]$: divisibility $p\mid q+1$ there would require $q+1$ to be a multiple of $6p$. More generally without the unit condition one always has
$$
       A_0(1+Y)-B_0(1+Y)F_p(Y)
                     \in\Psi_{p,h}(1+Y)\mathcal O_{K,p}[[Y]] .       \tag{5}
$$
We do not assume $B_0(1)$ is a unit in (5). Replacing a representative of $t_Q$ modulo $M$ changes the full raw first derivative by a multiple of $M$ over the old ring and can change its archimedean size. Formulas (1)–(5) use the stipulated least nonnegative representatives and compare genuine values, not a free choice of a first derivative.

### Uniform comparison of all logarithmic derivatives

With $\partial=X\,d/dX$, let $\mu_{p,j}$ be $\partial^j F_p(X-1)|_{X=1}$, equivalently the $j$th ordinary power moment of the physical Amice measure. From (4),
$$
       \partial^jG_N(1)\equiv \mu_{p,j}\pmod {p^{h}}
                          \qquad(j\ge0,\ c_p=0).                     \tag{6}
$$
Indeed $\Psi_{p,h}(X)=(X^p-1)\prod_{i=2}^h\Phi_{p^{2i-1}}(X)$. At $1$ every logarithmic derivative including order zero of the first factor is divisible by $p$, and all such derivatives of each subsequent factor are divisible by $p$ (the nonzero exponents in it are multiples of $p$). The iterated product rule gives $p^h$ for every order. All the logarithmic derivatives at one of a bounded Amice transform are integral. No factorial losses depending on $j$ occur in (6).

For completeness one can retain the same all-orders statement modulo $p^{h-c_p}$ if $h>c_p$. In the completed local power-series ring put $B_* =B_0(1)$. On every retained root, $B_0(\zeta)/B_*$ is the value of an integral unit power series. In fact cancel the pure $p$-factors $\prod_{i<h}\Phi_{p^{2i}}$ from the reference identity on the face. Their substitution at $X^{-1}$ instead of $X$ contributes the monomial $X^{-\sum_{i<h}\varphi(p^{2i})}$. The remaining reference factor is the signed $a_h^{V,V}(X^{-1})$ with $a_h^{V,V}(1)=p+1$. All factors of $U_N$ of index other than a power of $p$ are units in $\mathcal O_{K,p}[[Y]]$, since their constant at $X=1$ is one or a prime different from $p$. The scalar left-sphere factors divided by $B_*$ and these local unit factors differ from a $p$-unit only by the already canceled $p$-factors: explicitly $\prod_{q\ne p}c_{q,h_q}/B_*=\pm\prod_{q\ne p}q^{h_q-1}/(p+1)$ is a $p$-unit. Thus $B_0(X)=B_*U(X)+\Psi_{p,h}(X)H(X)$ for bounded integral $U,H$ near $X=1$ with $U(1)=1$. Distinguished division proves integrality of $H$ after applying the retained-root equality to the integral numerator. It follows from the preceding derivative estimate that every moment of $B_0/B_*$ is integral when $h\ge c_p$. Its moment of order zero is one. By (5), all moments of $(A_0-B_0 F_p)/B_*$ are divisible by $p^{h-c_p}$. In the ring of sequences of logarithmic derivatives at one the product law is binomial convolution. An integral sequence with constant term one has an integral inverse by the triangular product rule, so (6) follows at the stated reduced precision. This last argument concerns the moments, and does not require $B_0(1+Y)/B_*$ to be an integral power series.

Since $F_p(g_p^n-1)=h_n(C)/h_n(V)$ for positive $p+1\mid n$, the same coefficient array controls the native expansions used by those Hankel entries. Infinite usual primary group at $p$ gives $\mu_{p,1}=0$, hence divisibility of $\partial G_N(1)$ to the indicated precision. That derivative can be nonzero in characteristic zero, so dividing $G_N(\exp z)$ by $z^2$ can leave a genuine simple pole. Formula (6) does not discard that contribution to an integer-grid Hankel determinant. The finite Fourier and moment identities, degree bound and common height in this note do not decide the infinitude of study primes with nonzero central derivative.