# A whole tame norm at one fixed external conductor has exactly the original central slope at every ordinary prime and exponential decay in every complex embedding

Use the rational function $G_0$ of conductor $f=90$ on $A:y^2=x^3+225$, its true derivatives $J_r=\partial^rG_0(O)$, $K=\mathbf Q(\omega)$ and the primitive old residue character $t$. Fix a sufficiently large split prime $q=\lambda\bar\lambda$, a generator $U$ of $A[\lambda]$, and put $H=(\mathcal O_K/\lambda)^\times/\mu_6$, $h=|H|=(q-1)/6$. Choose $g$ generating $H$. For $\chi\in\widehat H$ and $r\in6\mathbf Z_{\ge0}$ set
$$
               Z_{r,\chi}=\sum_{j\in\mathbf F_q^\times}
                                   \chi(j)\partial^rG_0([j]U).
$$
For $n\ge6$ divisible by six set $k_n=(n+6)!^2/(n!(n+12)!)$ and
$$
 \begin{split}
   Z^*_{n,\chi}&=Z_{n,\chi}
       +(1-\chi(g))\,\frac{J_{n+6}}{J_6}\,Z_{6,\chi},\\
   V_{q,n}&=k_n^h\prod_{\chi\in\widehat H}
                  \frac{ Z^*_{n,\chi} Z_{n+12,\chi}}{Z_{n+6,\chi}^2}\in K,
       \qquad H_{q,n}=N_{K/\mathbf Q}V_{q,n}.
 \end{split}                                                          \tag{1}
$$
All reference factors here are original derivatives. The quotient is independent of the generator $U$: each resolvent with the same character transforms by the same root of unity. The product is fixed by all automorphisms over $K$, since they permute the characters of $H$, respect the indicated character values at $g$ and act on $U$ by a scalar. The denominators never vanish. For all sufficiently large $q$ and every $n\ge q-1$ the factors in the numerators are also nonzero, and $H_{q,n}$ is positive. There is an absolute constant with
$$
            |\log H_{q,n}|\ll q(\sqrt q-1)^{-n-1}.                     \tag{2}
$$
The same estimate holds for the logarithm near one at each complex embedding of $V_{q,n}$. This uses no finite Euler deletion. The base $\sqrt q-1$ can be chosen arbitrarily large in advance.

For each sufficiently large ordinary $p\ne q$, let $d_p$ be the order at zero of the original unit-restricted trivial-tame series and take $n_b=(p-1)p^b$. Then for some integer $c_{p,q}$ and every sufficiently large $b$,
$$
                         v_p H_{q,n_b}=2b d_p+c_{p,q}.                  \tag{3}
$$
Thus the slope of the rational norm, formed from the entire tame group with no choice of a nonvanishing nontrivial central character, is exactly twice the original central order. In particular slope at most six suffices for finiteness of the entire usual $p$-primary group by the rank-two bound and parity. The same single $q$ and the same numbers $H_{q,n}$ work for all these study primes. No assertion that the indicated slopes are at most six for infinitely many primes is needed in proving (1)–(3).

## The full product of Euler factors

In a fixed complex embedding write the period lattice as $\Omega\mathcal O_K$. For $r\ge6$ the old lattice expansion gives
$$
 Z_{r,\chi}=c\,(-1)^r r!(f\lambda/\Omega)^{r+1}
                         t(\lambda)^{-1}\chi(f)^{-1}L_{r,\chi},\qquad
 L_{r,\chi}=\prod_{(a)\nmid f\lambda}
                 (1-t(a)\chi(a)a^{-r-1})^{-1}.                         \tag{4}
$$
Here $c\ne0$ is fixed, the product is over prime ideals, and the uniform complex marking $U=\Omega/\lambda$ can be used. Another generator only changes character phases. To obtain (4), write the lattice variable as $fj+\lambda d+f\lambda v$, with $d$ the old residue label and $v\in\mathcal O_K$, then divide by the six-unit orbit. The products are absolutely convergent and bounded above and below by fixed positive constants in absolute value, uniformly for $r\ge6$. The unmarked $J_r$ has the analogous formula with the period factor $f/\Omega$ and no $\lambda$. These are the [genuine positive-weight Fourier resolvents](2026-12-13-the-entire-first-closed-disk-of-the-original-ordinary-series-has-a-totient-bound-and-at-most-one-quarter-of-the-first-digits-can-underread-the-central-order.md).

Expand the Euler logarithms and sum over every character of $H$. Orthogonality requires $a^m\bmod\lambda\in\mu_6$ for every surviving prime power, so a unique associate of $a^m$ is $1+\lambda v$, with $v\ne0$. Distinct prime powers determine distinct such integers. Consequently, uniformly for $r\ge6$,
$$
 \left|\sum_{\chi\in\widehat H}\log L_{r,\chi}\right|
       \le h\sum_{0\ne v\in\mathcal O_K}|1+\lambda v|^{-r-1}
       \ll q(\sqrt q-1)^{-r-1}.
$$
We used $|1+\lambda v|\ge(\sqrt q-1)|v|$ and the convergence of the sum of $|v|^{-3}$. This estimate also holds after omission of any common set of prime ideals. On taking the three balanced weights the fixed constants, phases and period powers in (4) cancel. The factorials give exactly $k_n$ in (1).

The first-layer zero-weight values have $|Z_{0,\chi}|\ll q$ uniformly. Indeed the fixed simple poles have distance $\gg q^{-1/2}$ from the grid, by multiplying by $90\lambda$, and disks of radius $R$ contain $O(1+qR^2)$ points; dyadic summation of inverse distances gives the bound. Also $|Z_{6,\chi}|\asymp q^{7/2}$ from (4). In (1) the extra term divided by $Z_{n,\chi}$ is $O((n+6)^6 q^3q^{-n/2})$ by (4) and the formula for $J_{n+6}$. The sum of these errors over the characters is absorbed in (2) for $n\ge q-1$, since $(1-q^{-1/2})^n$ absorbs any fixed power of $n$ and $q$ on this range as $q$ grows. The conjugate embedding has the conjugate grid and satisfies the same bounds. This proves all the archimedean assertions.

## The two unramified evaluations at a study prime

Fix a prime $\mathfrak p=(\pi)$ of $K$ over an ordinary $p\ne q$; both conjugate choices will be used. The $q$-division markings are étale. The germ of $G_0$ translated by each $[j]U$ is integral at $\mathfrak p$ outside fixed bad primes: the sections of order $q$ remain disjoint from the old poles. Let $u_p$ denote the ordinary unit differential marking at the chosen completion. Its Amice moments, with the finite character sum over $j$, give for $r=0,6,12$ and $\chi\ne1$
$$
 u_p^{-n_b} Z_{n_b+r,\chi}\ \longrightarrow\
       e_{\mathfrak p,\chi,r}Z_{r,\chi},\qquad
 e_{\mathfrak p,\chi,r}=1-\frac{\pi^{r+1}\chi(\pi)^{-1}}{p\,t(\pi)}.   \tag{5}
$$
Indeed on the units $x^{n_b}\to1$ uniformly and on the nonunits it tends uniformly to zero. Finite Fourier inversion gives the excluded nonunit moment by averaging over the $p$ connected division points. The distribution of the original rational function under $[\pi]$ gives the multiplier in (5): the $r$ derivatives give $\pi^r$, and reindexing $\pi j$ gives $\chi(\pi)^{-1}$. At $r=0$ any constant in the distribution disappears in the sum for $\chi\ne1$. At $r>0$ (5) holds also for $\chi=1$. In particular $u_p^{-n_b}J_{n_b+6}/J_6\to e_{\mathfrak p,1,6}$ by the same unshifted calculation.

Every nontrivial modified pivot has the exact limit
$$
 u_p^{-n_b} Z^*_{n_b,\chi}\ \longrightarrow\
       e_{\mathfrak p,\chi,0}Z_{0,\chi}
        +(1-\chi(g))e_{\mathfrak p,1,6}Z_{6,\chi}\ne0.                \tag{6}
$$
This is a characteristic-zero inequality. Under any complex embedding $|e_{\mathfrak p,\chi,0}|\le1+p^{-1/2}$, $|e_{\mathfrak p,1,6}|\ge p^{5/2}-1$, and $|1-\chi(g)|\gg1/q$ since $g$ generates $H$. The second term in (6) therefore dominates the first for all sufficiently large $q$, simultaneously in $p$ and $\chi$. The pivots for the other two positive weights in (1) are nonzero by (4) and $|\pi^{r+1}/p|=p^{(r-1)/2}>1$. The unit markings cancel exactly between the three weights in (1), and $k_{n_b}$ tends to $6!^2/12!$.

At the trivial character the modification vanishes identically. For $n>0$ the true distribution gives
$$
                   Z_{n,1}=(\lambda^{n+1}/t(\lambda)-1)J_n .
$$
At either study prime the multiplier tends to $\lambda/t(\lambda)-1\ne0$, as $\lambda$ is a unit and $p-1\mid n_b$. Finally
$$
                 v_p J_{n_b}=d_p(b+1)+O_p(1)
$$
with an eventually constant additive term, by the native unit-restriction Euler factor and the first nonzero coefficient of $C_p$. The orders computed using either conjugate study marking agree, also directly by this same rational $J_{n_b}$. All nontrivial factors have eventually constant normalized valuation by (5)–(6). Adding the two contributions to the rational norm proves (3).
