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