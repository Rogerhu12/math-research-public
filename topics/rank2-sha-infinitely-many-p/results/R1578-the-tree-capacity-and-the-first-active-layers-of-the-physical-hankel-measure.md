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
