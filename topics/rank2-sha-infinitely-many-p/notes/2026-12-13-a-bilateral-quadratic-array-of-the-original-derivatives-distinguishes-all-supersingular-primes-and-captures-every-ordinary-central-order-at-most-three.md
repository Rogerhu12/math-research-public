# A bilateral quadratic array of the original derivatives distinguishes all supersingular primes and captures every ordinary central order at most three

Let $J_n=\partial^nG_0(O)$ on $A:y^2=x^3+225$, with the Néron differential and the original rational normalization of the conductor-$90$ source. Fix any sufficiently large $N\in6\mathbf Z_{>0}$, with arbitrary $2$-adic valuation. From two finite arrays of original derivatives and their CM pullbacks we construct a positive integer $H(N)$. Outside a fixed set of small primes, **every prime factor** is split ordinary and has $d_p\le3$, where $d_p$ is the original trivial-tame central order. Hence the entire usual $\Sha(A/\mathbf Q)[p^\infty]$ is finite. On the native part the exact test is
$$
              p-1\mid N\quad\Longrightarrow\quad
              \big(p\mid H(N)\iff D_{p,v_pN}\le3\big),                 \tag{1}
$$
where $D_{p,h}$ counts original zeros on $v_p(X)\ge h+1$. In particular along $N=6\operatorname{lcm}(1,\ldots,n)$ **every** sufficiently large ordinary prime with $d_p\le3$ occurs eventually, and no large prime with $d_p>3$ ever occurs. This extends the [two-array test for central order two](2026-12-13-two-arrays-of-actual-cm-pullbacks-exclude-every-exterior-prime-from-an-integral-test-for-finiteness-of-the-whole-usual-primary-group.md), which used $v_2N=1$ to exclude the inert primes. Here supersingular reduction forces full rank for a genuine bilateral array, independently of all divisibility relations involving $p^2-1$.

## The two arrays and their finite windows

For the first array take five rows of $J_{N(s+i+j)}$, $0\le i<5$, $0\le j<4N+2$, and choose a fixed positive $s$ sufficiently large for the [strict shifted minors](2026-12-13-uniform-exponential-comparison-of-every-sparse-gram-matrix-of-the-original-derivatives-with-its-factorial-matrix-and-strict-positivity-of-all-shifted-minors.md). Make each rational row primitive over $\mathbf Z$ by a positive rational scalar. Append its CM pullback columns using the same row normalizations, so the entry originally at $i,j$ has multiplier $\alpha^{N(s+i+j)}$, where $\alpha=x+y\omega$ runs through $0\le x,y\le4N+1$ and their conjugates in $\mathcal O=\mathbf Z[\omega]$. Write $\mathfrak d$ for the ideal of its five-rowed minors.

For the second array take
$$
  K=(12N)^2,\qquad B=\left\lceil\log_2(1+|\operatorname{num}(J_K)|)\right\rceil,
  \qquad R=\left\lceil\sqrt{(4N+1)(B+1)/K}\right\rceil+1,
  \qquad W=\max(4N+1,R+8).
$$
The numerator is in lowest terms and $J_K\ne0$ by the lattice Euler product. Use the eight-rowed rational array
$$
             \mathcal T(i,j)=J_{K(1+(i-j)^2)},\qquad
                      0\le i<8,\quad -W\le j\le W.                    \tag{2}
$$
Make these eight rows individually primitive, and let $\mathfrak t$ be the ideal generated over $\mathcal O$ by their eight-rowed minors. Define $H(N)$ as the positive generator of $(\mathfrak d+\mathfrak t)\cap\mathbf Z$. Both ideals are invariant under conjugation, and $\mathfrak d$ contains a nonzero minor at the identity pullback. The proof below also gives full characteristic-zero rank of (2), by taking any one fixed sufficiently large inert prime and then $N$ large.

For every prime ideal $\mathfrak l\mid\mathfrak d$ above a rational prime $\ell$, with residue field of size $q$, the [pullback separation argument](2026-12-13-two-arrays-of-actual-cm-pullbacks-exclude-every-exterior-prime-from-an-integral-test-for-finiteness-of-the-whole-usual-primary-group.md) now gives
$$
                 \ell\le4N+1,\qquad (q-1)/\gcd(q-1,N)\le4.            \tag{3}
$$
Indeed five distinct nonzero $\alpha^N$ would kill every coefficient in a putative degree-four row relation at each $j$, contrary to row primitivity. The rational inputs alone suffice for this when $\ell>4N+1$, and otherwise the grid covers the residue field. In particular every split candidate has $p-1\mid12N$.

## Supersingular primes give independent translates

At every sufficiently large inert $p$, the rational differential and the source are integral on the smooth model off the old poles; this open contains the origin. The invariant derivation $\partial$ in characteristic $p$ has $\partial^p=0$ at a supersingular prime: its restricted $p$th power is the Hasse scalar times the invariant derivation. Consequently on the integral ring of the open, localized at $p$, $\partial^p$ maps integral regular functions into $p$ times that ring. One can equally work on affine opens with the integral vector field; restriction, repeated application and evaluation at $O$ give
$$
                          v_p(J_m)\ge\lfloor m/p\rfloor.               \tag{4}
$$
The fixed exceptional set includes all primes needed to spread out the function, the differential, the open and the good model.

If such $p\le4N+1$, set $u(t)=J_{K(1+t^2)}$ for $t\in\mathbf Z$. By (4), $v_p(u(t))>B$ for $|t|\ge R$, whereas $v_p(u(0))\le B$. Thus $b=\min_t v_pu(t)$ is finite and $v(t)=\overline{p^{-b}u(t)}$ has finite nonempty support in $|t|<R$. All eight rows of (2) see that full support after their respective translations, since $W\ge R+8$. Making the rational rows primitive therefore amounts modulo $p$ to using $v(i-j)$ and multiplying each row by a nonzero scalar. The bilateral translates of a nonzero finitely supported function on $\mathbf Z$ are linearly independent: its Laurent polynomial is nonzero and the Laurent polynomial ring over $\mathbf F_p$ is a domain. All eight full translates and their supports lie in the chosen window. This proves full residual rank. Together with (3) it excludes every sufficiently large inert prime from $H(N)$.

## Ordinary primes give polynomial translates of exactly twice the native degree

Consider a sufficiently large split $p$ satisfying (3), so $p-1\mid12N$. The [closed-disk bound](2026-12-13-the-entire-first-closed-disk-of-the-original-ordinary-series-has-a-totient-bound-and-at-most-one-quarter-of-the-first-digits-can-underread-the-central-order.md) gives $2D_{p,h}<p$ for every $h$. Put $h=v_pK$, $b=\min_n(v_p(a_n)+(h+1)n)$ for the actual series $C_p(X)=\sum_n a_nX^n$, and
$$
                    P(Y)=\overline{p^{-b}C_p(\exp(KY\log(1+p))-1)}.
$$
This polynomial has exact degree $D=D_{p,h}$. For every positive integer $Y$ the genuine moment comparison, including the unit-restriction Euler factor congruent to one, gives
$$
                   \overline{p^{-b}J_{KY}}=\bar u_p^{KY}P(Y).
$$
Here the ordinary unit marking has $\bar u_p^{p-1}=a_p(A)\in\mathbf F_p^\times$ by the [invariant derivation and Frobenius comparison](2026-12-13-frobenius-orbit-divisibility-of-the-entire-saturated-ordinary-hankel-rank-and-two-restrictions-on-every-exterior-fourth-factor-prime.md). Since $(p-1)^2\mid K$, the marking factor is **one**. This removal is essential for the quadratic indices, whose cross term is not a product of row and column scalars.

The polynomial $Q(T)=P(1+T^2)$ has exact degree $2D<p$ and cannot vanish on every residue. Each row in (2) covers every residue of $j$, so its raw minimum valuation is exactly $b$. After individual primitive normalization, the rows are translates of $Q(i-j)$ up to row units. Translations through all residues span the full polynomial space of degree at most $2D$: the binomial translation matrix is invertible on its successive leading terms since $2D<p$. Evaluation on $i=0,\ldots,7$ has rank $\min(8,2D+1)$. Thus the second array drops rank precisely when $D_{p,v_pK}\le3$.

If $p\mid H(N)$ then $d_p\le D_{p,v_pK}\le3$. The original bound $d_p\ge 2+\operatorname{corank}_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty]$ and evenness of that corank prove the stated finiteness. If $p-1\mid N$, the five-row first array has rank $\min(5,D_{p,v_pN}+1)$, by the ordinary primitive Hankel formula; the extra nonzero-direction columns just repeat identity columns in the residue field. The disk count is nonincreasing with depth, and $v_pK\ge v_pN$. This proves (1) and its eventual assertion. The resulting integers still require a growth argument to give infinitely many distinct prime factors.
