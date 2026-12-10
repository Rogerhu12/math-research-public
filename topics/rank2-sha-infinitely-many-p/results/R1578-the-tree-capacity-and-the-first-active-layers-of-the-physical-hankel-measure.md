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