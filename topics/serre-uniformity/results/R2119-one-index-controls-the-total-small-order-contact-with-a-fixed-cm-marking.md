# One index controls the total small-order contact with a fixed CM marking

**Theorem (proved).** Let $p\equiv1\bmod4$ be a sufficiently large nonsplit-normalizer prime for a non-CM elliptic curve over $\mathbf Q$ with $J$ integral, $H=h(J)$. Write $T=\mathbf Q(\sqrt p)$, $\varepsilon>1$ for the fundamental unit in a chosen real embedding, $R=\log\varepsilon$ and $u=\varepsilon^2$. Let $P_0$ be any rational CM reference given by a class-number-one imaginary quadratic order with $p$ inert in the CM field and prime to the conductor, using its CM marking. We include $J_0=0$ when $p\equiv2\bmod3$.

Write $P$ for the original point and for each prime $\ell\ge5$, $\ell\ne p$, let $a_\ell$ be their intersection multiplicity on the smooth proper normalizer model over $\mathbf Z_\ell$. In particular $a_\ell=0$ at different reductions, and otherwise this is the largest $a$ for which their marked sections agree modulo $\ell^a$. Define
$$
       d_\ell=\operatorname{ord}_{(\mathcal O_T/\ell)^\times}(u),
          \qquad c_\ell=\max\{c:u^{d_\ell}\equiv1\bmod\ell^c\}.
$$
Use the signed exponents $\nu,\nu_0$ of the line product in [the odd index theorem](R2119-the-large-odd-pell-index-on-the-original-curve-at-every-prime-one-modulo-four.md), i.e. $\log|r|=\nu R$ with signs kept in the logarithm. Then $M=|\nu-\nu_0|\asymp pH/R$ is nonzero and
$$
 \begin{gathered}
       a_\ell>0\quad\Longrightarrow\quad
              d_\ell\mid \gcd(M,\ell-(p/\ell)),\\
       \boxed{\displaystyle
              \sum_{\ell}(a_\ell-c_\ell)_+\log\ell\le\log M,\qquad
              \sum_{d_\ell\le L}a_\ell\log\ell
                           \ll R L\,\tau(M)+\log M .}                   \tag{1}
 \end{gathered}
$$
Here $\tau$ counts positive divisors, $L\ge1$ is arbitrary and all prime sums have the indicated exclusions. In particular, for fixed $0<\eta<1/2$, apart from contact of total weight $O_\eta(H^{1-\eta/2})$, every prime of contact satisfies
$$
            d_\ell>H^{1-\eta}/R,\qquad
            \ell\equiv(p/\ell)\pmod {d_\ell},\qquad
                            M/d_\ell\ll pH^\eta .                        \tag{2}
$$
The exceptional weight includes all contact below $H^{1-\eta}/R-1$ and is uniform over all the allowed CM references. The remaining congruences in (2) use at most $H^{o(1)}$ different moduli, from a single divisor set.

In particular when $p\equiv5\bmod12$,
$$
  \boxed{\displaystyle
        \sum_{\substack{5\le\ell\le L,\ \ell\ne p\\
                         3\nmid v_\ell(J)}} v_\ell(J)\log\ell
                  \ll R(L+1)\tau(M_0)+\log M_0 ,}                      \tag{3}
$$
where $M_0$ is the index difference with the CM point $j=0$. Thus the result also controls **full original valuations** on a branch selected without specifying the marking at the auxiliary primes.

## 1. Proof of the common bound

The norm minus one calculation and the cusp estimates in the odd index theorem apply to the CM references as well: they are integral, and the corresponding exceptional-line constants are unchanged. In particular $|\nu_0|R\ll p\log p$ by the uniform fundamental-domain estimate since rational CM invariants are a fixed finite list. For fundamental orders the exact absolute exponent is [the class-number product](R2119-a-class-number-formula-for-the-exact-line-product-across-every-ideal-class-of-the-actual-field.md). In contrast $|\nu|R\asymp pH$ and $H\gg p$. This proves the assertion on $M$. Also
$$
                   M\ll H^2,\qquad R\ll\sqrt p\log p\ll\sqrt H\log H .
$$

The function $r$ is a unit on the noncuspidal model over the integers of $T$ away from $p$. One may pull back its $12p$-th power to full level, where it is a product of integral Siegel units with integral inverses away from $p$, and use normality downstairs. Both points are noncuspidal at all these primes. Thus agreement modulo $\ell^{a_\ell}$ gives
$$
               u^{\nu-\nu_0}=r(P)^2/r(P_0)^2\equiv1
                                       \bmod\ell^{a_\ell}\mathcal O_T .
$$
The norm of $u$ is one. Its residue has order dividing $\ell-1$ at a split prime and $\ell+1$ at an inert one. At a split prime the two residues are inverses, with equal depths; at an inert prime the ring is unramified quadratic. Consequently if $a_\ell>0$, we have $d_\ell\mid M$ and
$$
                         a_\ell\le c_\ell+v_\ell(M).
$$
Indeed raising $u^{d_\ell}$ to a power prime to $\ell$ preserves the first depth, and raising to $\ell$ increases it by one by the binomial theorem. Summing the excess gives the first bound in (1).

For each fixed order $d$, **all** the ideals $(\ell)^{c_\ell}$ with $d_\ell=d$ divide $(u^d-1)$ simultaneously. Therefore
$$
       2\sum_{d_\ell=d}c_\ell\log\ell
         \le\log|N_{T/\mathbf Q}(u^d-1)|
         =\log\left(u^d(1-u^{-d})^2\right)\le2dR .
$$
Only divisors $d\mid M$ can contribute with positive contact. Summing over them up to $L$ proves the second bound, including all exceptional first depths $c_\ell$. Taking $L=H^{1-\eta}/R$ and using $\tau(M)=H^{o(1)}$ proves (2). In particular the retained moduli are $\gg H^{1/2-\eta}/\log H$.

## 2. Detecting actual contacts

When $\ell\nmid J_0(J_0-1728)$, $J\equiv J_0\bmod\ell$ and the common good model has Frobenius trace nonzero modulo $p$ and discriminant nonzero modulo $p$, one has
$$
                         a_\ell=v_\ell(J-J_0).
$$
Indeed over an unramified extension use the smooth elliptic moduli neighborhood, where twists do not affect the marking. Good models up to twist exist since both $j$ and $j-1728$ are units. Frobenius then uniquely specifies the Cartan, so both points have the same reduction. The coarse $j$-map is étale there, giving the equality of depths. For example this applies at ordinary primes satisfying $4\ell<p$ in that range of invariants.

At the elliptic center zero consider $p\equiv5\bmod12$, so $p$ is inert in $\mathbf Q(\sqrt{-3})$. There is exactly one geometric point above zero with ramification index one for $j$ on the normalizer curve. Indeed the projective order-three automorphism fixes exactly its own Cartan marking: it must lie inside any normalized Cartan by odd order, and its centralizer is that nonsplit Cartan. All other orbits of markings have size three. Over an unramified extension at $\ell\ge5$, $\ell\ne p$, take the local deformation $y^2=x^3+c x+1$. The full prime-to-$\ell$ marking lifts uniquely and $j=1728\cdot4c^3/(4c^3+27)$. Passing to the coarse model takes invariants for the stabilizer of the marking. Thus $j$ is a parameter at the fixed marking and has order three times a unit at all others, also on the integral model. This justifies the ramification assertion at every such prime.

If $v_\ell(J)>0$ is not a multiple of three, the reduction must be that single fixed marking, which is the reduction of $P_0$ for $J_0=0$. Hence $a_\ell=v_\ell(J)$ there. Applying (1) with order cutoff $L+1$ proves (3). In particular outside the small total weight in (2), these prime divisors of the actual numerator lie in the common large-order progressions.

Neither the divisor bound nor the size of each progression bounds the combined weight of all its large prime factors. The argument also leaves valuations divisible by three when their marking is different.
