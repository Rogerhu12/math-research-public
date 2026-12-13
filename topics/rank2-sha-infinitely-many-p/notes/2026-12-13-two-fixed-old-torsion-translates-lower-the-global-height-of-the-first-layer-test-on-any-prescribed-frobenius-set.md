# Two fixed old torsion translates lower the global height of the first-layer test on any prescribed Frobenius set

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $G\in K(A)$ be the conductor-ninety rational function of the original CM comparison. Fix a conjugacy class, or a nonempty union of classes, of any finite Galois extension $D/K$. We work at degree-one ordinary places $\mathfrak p=(\pi)$ satisfying this condition, where $p=\pi\bar\pi$, and where the $\pi$-torsion is connected. The fixed condition can include any previous splitting requirements. There is an additional fixed old division condition leaving positive density in the original set, two fixed torsion translates $V,W$, and a fixed number field $F/K$ with the following properties on this subset for sufficiently large $p$.

The genuine first-layer number $N_p\in F(\mu_{p-1})$ and a number $M_p\in F$ integral up to a single fixed denominator both satisfy
$$
 \min\{v_{\mathfrak p}(N),9\}
   =5+\min\{v_{\mathfrak p}(\partial^{p-1}G(O)/(p-1)!),4\}.             \tag{1}
$$
Here $N$ can be either number, and for $N_p$ the marked embedding gives the designated Teichmüller character. The bounds are
$$
 \max_\tau|\tau N_p|\ll p^6(\log p)^C,\qquad
 h(N_p)\le\tfrac{11}{2}\log p+O(\log\log p),\qquad
 \max_\tau|\tau M_p|\ll p^{19/2}(\log p)^C.                             \tag{2}
$$
In particular a valuation below nine implies finiteness of the whole usual $p$-primary on the original curve, by the [original four-digit comparison](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md). We use the exact first-layer formula of the [single-trace jet theorem](2026-12-13-one-logarithmic-height-integer-over-a-fixed-old-field-tests-the-original-four-digits-by-first-layer-tame-jets-and-a-single-trace.md). Its bounds for a general mark were seven and sixteen for the two houses. The two old shifts here remove the large constant from the parameter without losing its linear coefficient.

## Arranging the two translates

Choose a sufficiently large rational prime $\ell$ prime to $90$, unramified in $D$, and split in $K$. We may impose the Frobenius $[2]$ on $A[\ell]$ independently of $D$. Indeed at each of the two primes above $\ell$, inertia for the good ordinary CM curve acts by the full $\mathbf F_\ell^\times$ on the connected line and trivially on the étale line. This follows either from the tame first-layer formal group or from the local CM character. The two inertia groups generate the whole $(\mathcal O_K/\ell)^\times$. Every common subextension of $K(A[\ell])$ and $D$ is unramified at both primes, so it is trivial. Chebotarev now gives the positive-density assertion; prime ideals of other residue degrees have density zero.

There are $V,W\in A[\ell]$ at which all the following evaluations are finite and nonzero and
$$
 d=G(W)G([2]V)-G(V)G([2]W)\ne0.                                       \tag{3}
$$
In fact $\deg G([2]Z)=4\deg G$ whereas $\deg G(Z)=\deg G$. For a fixed $W$ away from the zeros and poles the rational function $G([2]Z)-(G([2]W)/G(W))G(Z)$ is nonzero and has degree of its polar divisor at most $5\deg G$. The number of excluded zeros and poles in the choice of either point is bounded independently of $\ell$. The $\ell^2$ points provide (3). Enlarge $F$ to contain these old points, the old denominator data, and the five-pole function $J$ of the single-trace theorem, taking a Galois closure over $K$ if needed. Set
$$
 H(Z)=G(W)G(V+Z)-G(V)G(W+Z),\qquad H(O)=0 .
$$
At every mark in question the CM Frobenius $\psi_A(\mathfrak p)$ acts by $[2]$ on the old points. Use the generator $\pi=\psi_A(\mathfrak p)$. The first connected distribution for $G$ gives exactly
$$
 s=\sum_{T\in A[\pi]}H(T)=\pi d.                                       \tag{4}
$$
Here the distribution is $\sum_TG(U+T)=\pi G([\pi]U)$ with this CM generator; equivalently a geometric unit may be absorbed in the generator since $G$ is invariant under the six units. Thus $v_{\mathfrak p}(s)=1$ at every place of $F$ above $\mathfrak p$ away from a fixed finite set, and every complex conjugate of $s$ is $O(\sqrt p)$. The marked Hasse identity of the [finite-translate theorem](2026-12-13-a-fixed-finite-set-of-geometric-translates-gives-logarithmic-height-integral-four-layer-inputs-for-the-original-critical-value-at-every-large-ordinary-prime.md) also gives $\partial^{p-1}H(O)\equiv-d\bmod\mathfrak p$. Thus the invariant parameter $X(Z)=\sum_{j\in\mu_{p-1}}H([j]Z)$ has its first possible coefficient a unit. This could alternatively be deduced by evaluating its integral series in the tame-linearizing parameter at $T$ using (4).

## Absolute sums and the average over embedded characters

Put $e=p-1$, $L(Z)=\sum_jG([j]Z)$, and at a primitive connected point $T$ put $a=\partial X(T)$, $b=\partial^2X(T)$, $c=\partial^3X(T)$, $z_i=\partial^iL(T)$. Define
$$
 B=-18a^4z_1+6s a^2(z_2a-z_1b)
       -s^2(z_3a^2-3z_2ab+3z_1b^2-z_1ac),\qquad N_p=\sum_{T\ne O}J(T)B(T).
$$
The five-pole function $J$ has a zero of order five at $O$. All conditions for the integral cubic interpolation in the single-trace theorem hold with $H$ in the parameter and the original $G$ in $L$. Its proof gives (1) for $N_p$. All functions and their derivatives have a fixed common vertical denominator and the old poles stay disjoint from the primitive labels at large $p$, including the connected place. The bounded degrees of the displayed monomials then give one fixed common denominator.

At a complex embedding and for any multiplicative character $\chi$ of $\mathbf F_p^\times$, replace all phases $\omega(j)^r$ in an order-$r$ derivative by $\chi(j)^r$. The absolute bounds on such derivatives are $O(p\log p),O(p^{3/2}),O(p^2)$ for $r=1,2,3$ by the lattice disk counts of the single-trace theorem. By (4) **each** of the three groups of monomials, including its $s^u$ for $u=0,1,2$, now costs at most $p^5(\log p)^C$. This also bounds the product of the individual absolute sums within each monomial. At a fixed nonzero $T_0$, the transformation of all groups under $T\mapsto [j]T$ is by $\chi(j)^{-5}$. Hence the remaining factor is
$$
 J_\chi=\sum_{j=1}^{p-1}\chi(j)^{-5}J([j]T_0).
$$
The absolute sum of the $J$ values is $O(p)$ and their squared absolute sum is $O(p\log p)$, by the same disk count for simple poles. Orthogonality, and the at most five characters above each fifth power, give
$$
 \frac1e\sum_{\chi}|J_\chi|^2\ll p\log p.                               \tag{5}
$$
This proves the house bound for $N_p$. Over each embedding of the fixed $F$, the embeddings of $F(\mu_e)$ form a subset of at least $\varphi(e)/[F:\mathbf Q]$ of the full $e$ characters. The ratio $e/\varphi(e)\ll\log\log(3e)$, so Jensen's inequality for $\log(1+|J_\chi|^2)$ and (5) give the height bound of (2), the fixed denominator costing $O(1)$.

## Preserving the four digits over the fixed field

Expand a monomial in the group with $s^u$, grouping its unweighted terms by $h=\prod j_\nu^{r_\nu}\bmod p$, where the derivative orders $r_\nu$ add up to five. Sum over all $T\ne O$ and include the factor $J(T)$, the coefficient of the monomial, and $s^u$. Denote the resulting coefficient after adding within the group by $C_{u,h}\in F$. It is in $F$ since all the $T$ are permuted by Galois over $F$, the $j_\nu$ are integers, and the old factors are in $F$. At each place of $F$ above $\mathfrak p$,
$$
                       v_{\mathfrak p}(C_{u,h})\ge1+u.                 \tag{6}
$$
Each summand has valuation at least $5/e+u$ since the remaining derivatives are integral there and $J(T)$ has valuation $5/e$. The sum lies in a fixed field unramified at the large prime, so its valuation is an integer. This proves (6). For $\widehat C_u(\chi)=\sum_h\chi(h)C_{u,h}$, the derivative estimate and (5) give uniformly in each complex embedding
$$
                 \sum_h|C_{u,h}|^2
                      =\frac1e\sum_\chi|\widehat C_u(\chi)|^2
                      \ll p^{11}(\log p)^C.                            \tag{7}
$$

For each $h,u$ choose an Eisenstein integer $m_{u,h}\equiv\omega(h)\bmod\mathfrak p^{8-u}$ at the marked embedding. Such a residue lies in $\mathcal O_K/\mathfrak p^{8-u}$ since $K_{\mathfrak p}=\mathbf Q_p$. We may make these choices independently at random with mean zero and $|m_{u,h}|\ll p^{(8-u)/2}$: the vertices of a translated fundamental parallelogram of the lattice $\pi^{8-u}\mathcal O_K$ containing the origin all represent the class, and the origin is a convex combination of the vertices. Their conjugates have the same bound and mean zero. Put $M=\sum_{u,h}m_{u,h}C_{u,h}$. Equations (6) and the congruences give $M\equiv N_p\bmod\mathfrak p^9$ at the marked embedding. For every fixed embedding $\tau$ of $F$, independence, zero mean, and (7) show that $\mathbf E|\tau M|^2\ll p^{19}(\log p)^C$. Sum this over the finitely many embeddings. Some actual choices therefore satisfy the house bound in (2) simultaneously, proving (1) for $M_p=M$. This existence uses only lattice convexity and the elementary second moment.

The extra division condition leaves a positive-density set inside every prescribed finite Frobenius set, but it excludes complete splitting of the added old torsion. If it split completely, (3) with that Frobenius would vanish. Neither the height estimate nor the marked jet formula supplies an independent cross-prime nonvanishing of the fourth-order source.