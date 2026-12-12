# R2392 — Exact rational prime support and reduction-order cost for detecting every strict CM class

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exact-rational-prime-support-and-reduction-order-cost-for-detecting-every-strict-cm-class.md)。以下保留全部证明正文。

# Exact rational prime support and reduction-order cost for detecting every strict CM class

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $P$ any finite nonempty set of good split primes $p>37$. Choose a prime $\pi_p$ over each $p$, an exponent $m_p\ge1$ and one orientation of the corresponding CM character $\psi_p$. Let $D_{p,m}$ be the strict group from [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md), with coefficients $A_{p,m}=E[\pi_p^m]$, unramified outside $2,3,5,p$ and locally zero at those places. Set
$$
 d_p=\dim_{\mathbf F_p}D_{p,1}=1+s_p+h_p ,
 \qquad s_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
$$
Here $h_p$ counts the nonzero finite cyclic factors in the ordinary scalar class module of [R2232](../notes/2026-12-12-one-fixed-point-removes-the-old-line-from-the-ordinary-class-group-quotient-at-every-split-study-prime.md). A set $\mathcal L$ of good rational primes disjoint from $P\cup\{2,3,5\}$ detects the groups at the given depths if simultaneous localization at all $K$-places over $\mathcal L$ is injective on every $D_{p,m_p}$. For the arithmetic representatives in [R2388](../notes/2026-12-12-smallest-simply-connected-centers-realizing-the-original-cm-strict-groups-by-congruence-points.md), the values at a good place are already determined on reduction to its residue field, by the integral connecting homomorphism for the finite étale central kernel.

Every detecting set satisfies
$$
 |\mathcal L|\ge t:=\max_{p\in P}\left\lceil d_p/2\right\rceil,\qquad
              \prod_{p\in P}p^{m_pd_p}\ \mid\
                         \prod_{\ell\in\mathcal L}\#E(\mathbf F_\ell).     \tag{1}
$$
Both bounds are attained simultaneously. There are $t$ distinct rational primes, all split in $K$, which detect every group and for which
$$
                   \sum_{\ell\in\mathcal L}v_p(\#E(\mathbf F_\ell))
                                       =m_p d_p\quad(p\in P).             \tag{2}
$$
One can prescribe the positions of the $d_p$ active places among the $2t$ ordered places above these rational primes, independently for each $p$. At a prime with $a$ active places for $p$ the valuation in (2) is exactly $a m_p$.

The cost $m_pd_p$ includes a full $m_p$ for *each* finite error, even when the error only has order $p$. The length of $D_{p,m_p}$ itself is only $(1+s_p)m_p+\sum_i\min(f_{p,i},m_p)$ for the finite exponents $f_{p,i}$. A separate unconditional finite bound for a detecting set at one prime uses only the discriminant of the bare one-sided linear division field.

## Why an order-$p$ error costs a whole local level

Fix $p$ and abbreviate $m=m_p$. The coefficient inclusion $A_{p,1}\to A_{p,m}$ identifies $D_{p,1}$ with the subgroup $D_{p,m}[p]$. Indeed the ordinary class formula in R2152 and [R2372](../notes/2026-12-12-the-minimum-discriminant-affine-cm-field-tree-has-exactly-p-to-the-usual-corank-infinitely-prolongable-children.md) identifies the two groups with $\operatorname{Hom}(C,\mathbf Z/p^j)$ at $j=1,m$, with the coefficient inclusion given by $p^{m-1}$. Alternatively $H^0(K,A_{p,j})=0$ and the same vanishing holds at the exceptional places in the strict condition. Exactness for coefficients, first globally and then at those places, gives the same socle identification. Testing injectivity on a finite $p$-group is equivalent to testing it on its subgroup killed by $p$.

At a good place $v$ away from $p$, put $a=\psi_p(\operatorname{Fr}_v)$. The local unramified group is $A_{p,m}/(a-1)A_{p,m}$. On a residual class, the coefficient inclusion sends an unramified Frobenius value $x$ to $p^{m-1}x$ in this quotient, using compatible bases. This is zero unless $a\equiv1\bmod p^m$. At a place where $a\equiv1\bmod p^m$ the localization gives one residual row on $D_{p,1}$. Consequently at least $d_p$ such places are required.

At a split rational prime the Frobenius scalars at the two $K$-places are the two CM Frobenius eigenvalues for $E/\mathbf F_\ell$, using the same embedding at $p$. Their values subtracted from $1$ have product $\#E(\mathbf F_\ell)$. At an inert rational prime $\ell$ there is just one $K$-place. The rational Frobenius trace is zero, so its square on the Tate module is $-\ell$ and $\#E(\mathbf F_\ell)=1+\ell$. Thus each active place costs at least $m$ in the rational point count, including at inert primes despite their residue degree two. This proves (1).

## Residual rows in both orientations over the joint linear field

For each $p$ use the field $F_{p,m_p+1}^{\mathrm{full}}=K(E[p^{m_p+1}])$ of *both* division slots and let $L$ be their compositum. Its Galois group over $K$ is
$$
       \Delta=\prod_{p\in P}((\mathbf Z/p^{m_p+1})^\times)^2.           \tag{3}
$$
Indeed at each study place the height-one ordinary formal module gives full inertia on its connected slot, the opposite slot is unramified, and every different study prime has good reduction with prime-to-residue-characteristic coefficients there. These inertia images supply separately every factor in (3).

Restrict to $G_L$ the residual strict groups $D_{p,1}$ and $cD_{p,1}$ in the conjugate slot, where $c$ is complex conjugation. Restriction is injective on each by inflation-restriction: the abelian $\Delta$ has an element acting as $-1$ on that coefficient, so $H^1(\Delta,A_{p,1})=0$, and likewise for the conjugate. Let $J/L$ be their joint evaluation field. After a choice of bases the two rows at $p$ take values in $D_{p,1}^*=\operatorname{Hom}_{\mathbf F_p}(D_{p,1},\mathbf F_p)$, with the second indexing transported by $c$. The full translation group over $L$ is
$$
             \operatorname{Gal}(J/L)\simeq
                  \prod_{p\in P}\big(D_{p,1}^*\oplus D_{p,1}^*\big).      \tag{4}
$$
Each projection surjects since its annihilator is the kernel of restriction on the corresponding strict group and is zero. The image splits into its primary components. At fixed $p$ conjugation by a lift of $(-1,1)$ on the two residual slots acts on the row spaces with opposite signs. The image is stable under this action, and $2$ is invertible, so it splits into the two projections. This proves (4), without a condition on the sizes or relative orders of the different primes. The field is Galois over $K$ and stable under $c$.

For the $j$th rational prime require it to split in $K$ and choose an orientation $v_j$. At each of the two places specify its $p$-scalar modulo $p^{m_p+1}$ to be $1+p^{m_p}$ if active and $-1$ otherwise. Viewed at $v_j$, these are the two independently specified coordinates of (3). On active slots the residual local rows can be prescribed arbitrarily in any chosen lift of these linear data: changing a lift by (4) adds every tuple of rows. The residual scalar at an active place is $1$, so coboundaries vanish there. A conjugate or a change of basis only rescales a row, and the conjugate slot at $v_j$ gives the original slot at $v_j^c$. Choose the rows on the prescribed $d_p$ active positions to be a basis of $D_{p,1}^*$, separately for every $p$.

Chebotarev over $K$ now supplies infinitely many degree-one primes for each choice. Passing to the conjugacy class of a chosen lift preserves the required row lines at active slots: multiplication by a coefficient scalar is the only change, since the linear scalar on an active slot is $1\bmod p$. The degree-two primes over $\mathbf Q$ have density zero among the prime ideals of $K$. Hence the rational primes can be chosen split and pairwise distinct, with an orientation as specified. The basis test gives injectivity, and the prescribed scalars give precisely the point counts in (2).

There is also an exact tuple density. Fix any schedule of active and inactive places, allowing $k_p$ active coordinates at $p$ in place of $d_p$, in a fixed ordered list of rational primes oriented at $K$. Conditional on the linear phases just given, the relative density of tuples detecting every $D_{p,m_p}$ is
$$
               \prod_{p\in P}\ \prod_{i=0}^{d_p-1}(1-p^{i-k_p})          \tag{5}
$$
when every $k_p\ge d_p$, and zero otherwise. Here one counts ordered degree-one primes of $K$ with distinct underlying rational primes, in independent norm boxes tending to infinity. Repeated rational primes have relative density zero. The rows from a given lift are jointly uniform on (4) in that fiber, up to conjugacy, and full rank is unchanged by row rescaling. The usual full-rank count on $k_p$ independent rows gives (5). For split rational primes without a chosen orientation, one must account for interchanging the two places when imposing the schedule.

## A bounded test without the evaluation-field discriminant

For a single study prime $p$ and depth $m$, let $F=K(E[\pi^m])$, $n=[F:\mathbf Q]$, $r_2=n/2$ and
$$
                B(F)=\left(\frac4{\pi_{\rm circ}}\right)^{r_2}
                                  \frac{n!}{n^n}\sqrt{|\operatorname{disc}F|}.
$$
Here $\pi_{\rm circ}$ is the usual real constant. The places $v$ of $K$ outside $2,3,5,p$ which split completely in $F/K$ and have absolute norm at most $B(F)$ already detect $D_{p,m}$. In particular at most $d_p$ of the underlying rational primes of this size suffice. This bound involves only the bare linear field at the requested depth.

Take any nonzero residual strict class $y\in D_{p,1}$. It restricts to a nonzero character $Y:G_F\to\mathbf F_p$: inflation from $\operatorname{Gal}(F/K)$ has zero $H^1$ by $-1$. The character is everywhere unramified and is zero at the old and study places, so defines an ordinary class-group character. By the Minkowski ideal bound the prime ideals of $F$ of norm at most $B(F)$ generate its class group. Choose one, $w$, with nonzero $Y(\operatorname{Fr}_w)$. It lies outside the excluded set. Write $v$ for its place in $K$, $a=\psi_p(\operatorname{Fr}_v)\bmod p^m$, and $f=\operatorname{ord}(a)$. If $\sigma$ is a Frobenius lift at $v$, evaluating the residual cocycle on $\sigma^f$ gives
$$
                   Y(\operatorname{Fr}_w)
                       =(1+a+\cdots+a^{f-1})\,y(\sigma)\quad\bmod p.
$$
Changing a prime above $v$ can rescale this value, preserving nonvanishing. If $a\not\equiv1\bmod p$, the geometric sum vanishes. If $a\equiv1\bmod p$ but $a\ne1\bmod p^m$, then $p\mid f$ and the sum again vanishes. Therefore $a=1\bmod p^m$, $f=1$, and $N v=N w\le B(F)$. The socle localization of $y$ at $v$ is genuinely nonzero. This handles every nonzero residual class, proving injectivity. A basis of the dual can be selected from the resulting rows. For the ideal bound see [Stein, Algebraic Number Theory, Chapter 7](https://wstein.org/books/ant/ant/ch_classgroup.html).

The same proof works with any uniform class-group generator bound for $F$. In particular, *assuming the extended Riemann hypothesis in Bach's theorem* for the relevant Hecke characters, one may replace $B(F)$ by $12(\log|\operatorname{disc}F|)^2$; see [Bach, Explicit bounds for primality testing and related problems, Theorem 4](https://doi.org/10.1090/S0025-5718-1990-1023756-8). The bounds (1)–(5) and the Minkowski test are unconditional. The simultaneous sharp test and the Minkowski test assert different size controls: the latter bounds each auxiliary norm and may use up to $d_p$ rational primes.

Thus $d_p$ is exactly the least possible total rational-point valuation cost divided by $m$ at any one depth; the cost is independent of the exponent distribution of the finite errors. For example a certified detection of the whole group at total valuation less than $3m$ forces $s_p=0$ by parity. An effective finite search region supplies all rows needed for an individual $p$, but the argument provides no infinite set of $p$ on which their span has dimension at most two.
