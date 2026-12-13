# Finitely many fixed CM trace multipliers give four exact native digits in the small confluent ratio on an unbounded sequence of determinant orders

Let $A:y^2=x^3+225$, $G_0$, $J_s=\partial^sG_0(O)$ and the two functions $B_{n,m},F_{n,m}$ be as in the [one-principal-part trace theorem](2026-12-13-confluent-determinants-of-the-original-divided-derivatives-have-just-one-principal-part-in-each-product-and-a-fixed-field-additive-trace-with-a-nearly-full-degree-saving.md). There are arbitrarily large fixed integers $m$ and, for each of them, a fixed positive integer $k>12(m-1)$ with the following property. At every sufficiently large split ordinary $p=\pi\bar\pi$, choose $n=k(p-1)$ and set
$$
 \mathcal B=(n!)^m B_{n,m},\qquad \mathcal F=(n!)^m F_{n,m},
 \qquad A_0=m(n+1)+6m(m-1),\qquad D=n+12(m-1)+1 .
$$
All the additional endomorphisms $[j]$ and all rational coefficients $w_j$ in
$$
            Y_p=\frac{S_\pi(\mathcal B)}
                         {\sum_j w_j S_{j\pi}(\mathcal F)},\qquad
            S_\alpha(H)=\sum_{T\in A[\alpha],\,T\ne O}H(T),            \tag{1}
$$
are fixed independently of $p$. The ratio belongs to $K=\mathbf Q(\sqrt{-3})$ and is nonzero. At the marked prime,
$$
                 \min\{-v_\pi Y_p,4\}=\min\{v_pJ_{k(p-1)},4\}.         \tag{2}
$$
In particular a marked denominator of valuation at most three certifies finiteness of the **whole usual primary group** on the original curve. At both complex embeddings,
$$
 \log|Y_p|\le-\tfrac12(A_0-D)\log p+O_{m,k}(n).
                                                                         \tag{3}
$$
The absolute logarithmic Weil height satisfies
$$
             h(Y_p)\le \tfrac12 A_0\log p+
                           \tfrac12 mn\log n+O_{m,k}(n).               \tag{4}
$$
The second term in (4) retains the residual factorial cost at moving weight. Bound (3) concerns cancellation in the actual archimedean values. One could replace four by any fixed precision by increasing the fixed list.

## Normal orders and a genuine unit at the origin

Write $b_i=J_{6i}$. Their Hankel form on $\mathbf Q[T]$, specified by $L(T^i)=b_i$, has no nonzero radical: such a polynomial would give a constant-coefficient recurrence for every $b_i$, whereas the original lattice Euler expansion gives factorial growth along this sequence. Its leading Hankel determinants are therefore nonzero in arbitrarily large orders. For details suppose order $m$ is nonsingular (start at $m=0$), and choose the monic $q_m$ of degree $m$ orthogonal to all lower powers. Let $r\ge m$ be the first with $L(T^r q_m)\ne0$. On degrees at most $r$ use the basis of the first $m$ powers followed by $q_m,Tq_m,\ldots,T^{r-m}q_m$. The cross block vanishes. The new block is zero below the first nonzero antidiagonal $i+j=r-m$, where its entries all equal $L(T^r q_m)$. Thus order $r+1$ is nonsingular. This inductively gives the assertion.

Fix one such $m\ge2$. We can choose a fixed $k>12(m-1)$ for which
$$
           \det\left[\frac{J_{6(i+j)}}{\prod_{a=1}^{6(i+j)}(a-k)}\right]
                               _{0\le i,j<m}\ne0.                      \tag{5}
$$
Indeed multiplication by the row and column powers $k^{6i}$ and $k^{6j}$ gives the original nonsingular determinant in the limit $k\to\infty$. At $n=k(p-1)$ all $(n+1),\dots,(n+12(m-1))$ are $p$-units for large $p$. The ordinary marked moment formula for $J_{n+s}$, at every fixed $s=6(i+j)>0$, reduces $u_p^{-n}J_{n+s}$ to $J_s$ modulo $p$: $x^n=1$ on the residue units and the nonunit contribution at $s>0$ is zero modulo $p$. At $s=0$ both residues are zero by $J_0=0$ and the double zero of the original series. Thus (5) gives $v_p\mathcal B(O)=0$ for all large ordinary $p$. All the $J_{12i}$ for $i\ge1$ are nonzero, so also
$$
                         v_p\mathcal F(O)=v_pJ_n.                      \tag{6}
$$
The functions are integral on the good complement of the old poles at $p$. Connected $\pi$-division points all reduce to the origin; hence $S_\pi(\mathcal B)\equiv-\mathcal B(O)$ in the residue field and is a marked unit.

## Precision from fixed genuine division traces

For $H=\mathcal F$ use the full old-pole trace expansion
$$
  S_\alpha(H)=N(\alpha)c_H-H(O)+
          \sum_{l=1}^{A_0}\alpha^l C_l(H;\alpha)
$$
of the preceding note. At the marked prime all its old Laurent coefficients $a_{P,l}$ have
$$
       v_\pi(a_{P,l})\ge-(A_0-l)/(p-1),\qquad
       v_\pi(C_l(H;\pi))\ge -A_0/(p-1).                               \tag{7}
$$
To check this, use the integral parameter $t=-x/y$ translated to the old pole, and its series $t(z)=z+\cdots$ in the additive coordinate. The coefficient of $z^j$ in $t(z)/z$ has valuation at least $-j/(p-1)$, since $\partial^{j+1}t$ is integral at the origin and $v_p((j+1)!)\le j/(p-1)$. The same slope bound holds for every integral positive or negative power of this unit series, by its binomial expansion. The expansion of $t^{A_0}H$ is integral because the old poles remain disjoint and all the weight denominators $n+a$ above are $p$-units. Substituting $t(z)$ gives the first inequality of (7). For $l\ge2$ the zeta derivative $E_l(P')$ at any marked old point has valuation at least $-(l-1)/(p-1)$, by the integral derivatives of $\wp$ and its denominator $(l-1)!$. For $l=1$ the finitely many old completed zeta values are integral outside a fixed set. This proves (7).

Put $L=mk+6$. Take the $L+1$ nodes $j=1+90t$, $0\le t\le L$, and the rational Lagrange weights $w_j$ for evaluation at zero of polynomials of degree at most $L$ on these nodes. In particular $\sum w_j=1$ and $\sum w_jj^l=0$ for $1\le l\le L$. Exclude the fixed primes of their denominators and of the nodes. All nodes are congruent to one on the old labels. The terms $N(j\pi)c_H$ thus disappear through the moment at $l=2$, as do all $l\le L$ terms in the trace formula. It gives exactly
$$
 \sum_j w_j S_{j\pi}(\mathcal F)
     =-\mathcal F(O)+\sum_{l>L}\pi^l C_l(\mathcal F;\pi)
                                                  \sum_j w_jj^l .
$$
Here $A_0/(p-1)=mk+O_m(1/(p-1))$. By (7) the tail is zero modulo $p^4$ for all sufficiently large $p$. Combined with (6) and the genuine unit numerator this proves (2), whenever the denominator is nonzero. The next estimate verifies its nonvanishing uniformly.

## Complex size and global denominators

On fixed complex circles about each old pole, the divided derivatives $\partial^dG_0/d!$ have absolute value at most $C^{d+1}$ by Cauchy's formula on smaller pole-free disks. Thus all additive Laurent coefficients of $\mathcal B,\mathcal F$ are bounded by $(n!)^m C_m^{n+1}$, enlarging $C_m$ to cover the radii and the degrees $O_m(n)$. The old values $E_l(P')$ are $O(C^{l+1})$, by their convergent lattice sums for $l>2$ and fixedness in the two remaining degrees. Formula (3) of the preceding note therefore gives
$$
                 |S_\pi(\mathcal B)|\le (n!)^m e^{O_m(n)}p^{D/2}.
$$

There is a uniform main term for the denominator on each of the finitely many nodes. In complex labels $T=\Omega b/(j\pi)$, the normalized derivative $g_d(T)$ for $d\in6\mathbf Z$ has fixed residue multiplier times $(fj\pi/\Omega)^{d+1}$ times the absolutely convergent sum of $t(a)a^{-d-1}$ on the congruence $a\equiv fb\bmod j\pi$, with a common old phase $t(j\pi)^{-1}$. This expansion follows by grouping the original lattice over the old classes, and holds for the composite modulus $j\pi$ as well. In the sum of the products over nonzero labels the all-unit leading terms occur in the six labels with $fb\equiv u\bmod j\pi$, $u\in\mu_6$; the residue characters and powers make the six contributions identical. Tuples containing a nonunit ideal generator have total absolute contribution $O_m(2^{-n/2})$ after the displayed scaling: bound by the product of unrestricted absolutely convergent tails, and bound one nonunit factor using $|a|^2\ge2$. This bound is uniform in the modulus, even when a label is imprimitive. Hence the leading term at $j$ has magnitude $(n!)^m |f/\Omega|^{A_0}(j\sqrt p)^{A_0}$ times a fixed positive factor bounded away from zero. The largest fixed node dominates the remaining finitely many nodes as $n\to\infty$, and its weight is nonzero. This proves
$$
       (n!)^m e^{-O_{m,k}(n)} p^{A_0/2}
         \ \le\ \left|\sum_jw_j S_{j\pi}(\mathcal F)\right|
         \ \le\ (n!)^m e^{O_{m,k}(n)} p^{A_0/2}.
$$
It proves (3), at either complex embedding, and also the required nonvanishing.

For (4), one fixed integer $B>0$ permits $B^{O_m(n)}$ to clear all fixed bad vertical denominators of both functions in integral Néron charts after fixed potential good reduction. Indeed scale $G_0$ and the derivation to be integral away from the old poles, then iterate the derivation. At each bad prime some prime-to-residue-characteristic factor remains in the order of every primitive old pole, and the division points used here have order coprime to $90$; the sections remain disjoint. At good primes the only extra rational denominators are cleared jointly by $\big(\prod_{a=1}^{12(m-1)}(n+a)\big)^m$ and the fixed denominator of the $w_j$. The traces over the entire nonzero kernels descend to $K$ by invariance under Galois. At every remaining good inert $\ell$ the invariant derivation satisfies $\partial^\ell=0$ on the reduction by supersingularity. Each integral raw derivative of order at least $n$ is consequently divisible by $\ell^{\lfloor n/\ell\rfloor}$ on the good open, also before evaluating at division points. After the indicated common denominator has been cleared, the two integral entries have a joint divisor
$$
                \prod_{\ell\le n,\ \ell\ {\rm good\ inert}}
                                     \ell^{m\lfloor n/\ell\rfloor}.
$$
One may omit the fixed primes from all sums. The logarithm of this divisor is $\tfrac12 mn\log n+O_m(n)$ by the prime number theorem and Mertens' estimate for a fixed residue class; the floors cost $O_m(n)$. Cancel it in the projective height of the two entries. The complex upper estimates, $\log n!=n\log n+O(n)$ and the exponential old clearing give (4). This proves the full height bound without assuming any extra cancellation at other ordinary primes. The estimates do not yet force infinitely many of the denominators in (2) to have marked valuation at most three.
