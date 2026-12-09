# Free wild group-ring submodules in the ordinary class groups forced by an original real Fermat lift

Let $E/\mathbf Q$ be non-CM with a genuine nonsplit-normalizer prime $p>37$. Assume $0<v_pj(E)\not\equiv0\bmod3$ and $L=\mathbf Q(E[2])$ totally real. Let $k=L^{A_3}$. Then $p\equiv2\bmod3$, $L/\mathbf Q$ has group $S_3$, and $p$ is inert and unramified in $k$. These statements and the actual residue labels are proved in the [first cyclotomic digit theorem](R2119-a-relative-ideal-class-from-the-original-fermat-coordinates-over-the-real-quadratic-resolvent.md). Choose one actual ordering of the nonzero two-torsion labels and its Legendre parameter $\lambda$. Assume that

$$
                 \lambda=x^{p^s},\qquad 1-\lambda=y^{p^s},
                 \qquad x,y\in L,\quad s\ge1.                      \tag{1}

$$
For example this holds at the attained global root exponent of the original normalized cubic mark by the [ordinary Kummer quotient theorem](R2119-one-ordinary-kummer-quotient-for-all-cubic-contact-levels-and-original-poles.md). The statement uses (1) itself and does not replace it by a local root.

Put $K_j=k(\zeta_{p^j})$, $1\le j\le s$, with a compatible choice of roots of unity. Its Galois group over $\mathbf Q$ is a product because the real quadratic field $k$ is unramified at $p$. Write $\iota$ for the involution acting on $k$ alone, $c$ for complex conjugation, $\Delta\simeq\mathbf F_p^\times$ for the Teichmüller part of the cyclotomic group, $\Gamma_j=\operatorname{Gal}(K_j/K_1)\simeq C_{p^{j-1}}$, and $\widetilde\omega$ for the Teichmüller character. For an odd $m\bmod p-1$ let $e_m$ be the integral $p$-adic idempotent for the character $\chi_k\widetilde\omega^m$ of $\langle\iota\rangle\times\Delta$; it acts on the actual ordinary $p$-primary ideal class group. In particular this summand is negative under both $\iota$ and $c$.

The set $\mathcal M_p$ in the first-digit theorem consists of the odd $1\le m\le p-2$ passing its explicit residue test. Equivalently

$$
    \sum_{r=1}^{p-1}r^{m-1} f_0(r)\not\equiv0\bmod p,\qquad
    \bigl(f_0(0),\ldots,f_0(5)\bigr)=(1,0,-1,-1,0,1),

$$
where $f_0$ is periodic modulo six. The degree-one digit $m=1$ always appears. Write $r_p=|\mathcal M_p|$. The previously established count is $r_p\ge(1/4-O(1/\log p))p$ for large $p$. Only the exact class-order conclusion of the first-digit theorem is required below. Its bottom-digit proof uses (1) and the stated own-prime residue of the original Legendre coordinates; it does not use an inequality between s and an attained normalizer depth.

**Theorem.** For every $1\le j\le s$ the ordinary ideal class group of $K_j$ contains the following subgroup, with its indicated group actions:

$$
     \bigoplus_{m\in\mathcal M_p}
        \left((\mathbf Z/p^s)[\Gamma_j]\otimes\chi_k\widetilde\omega^m\right)
            \ \lhook\joinrel\longrightarrow\ \mathrm{Cl}(K_j)[p^s].       \tag{2}

$$
Thus $p^{s r_p p^{j-1}}$ divides the ordinary class number $h(K_j)$. At $j=s$ each indicated tame component has at least $p^{s-1}$ independent elements of exact order $p^s$. The generators can be chosen compatibly under the ordinary ideal norms from each level to the preceding one. The assertion gives a submodule, without requiring equivariant splitting in the entire class group.

## The norm-compatible original ideals

Set $X_j=x^{p^{s-j}},\,Y_j=y^{p^{s-j}}$. In $L(\zeta_{p^j})$ define

$$
 Z_j=\frac{X_j+\zeta_{p^j}Y_j}{X_j+\zeta_{p^j}^{-1}Y_j},\qquad
 D_j=\prod_{\sigma\in S_3}\sigma(Z_j)^{\operatorname{sgn}\sigma}.

$$
The extensions $L$ and $\mathbf Q(\zeta_{p^j})$ are disjoint: $L$ has only the quadratic $k$ as a nontrivial abelian subfield and $p$ is unramified there. Thus each displayed action fixes the root of unity. The real $X_j,Y_j$ are nonzero, and all the displayed factors are nonzero. The alternating product is in $K_j$ and satisfies $cD_j=\iota D_j=D_j^{-1}$.

There is a unique fractional ideal $\mathfrak d_j$ of $K_j$ such that $(D_j)=\mathfrak d_j^{p^s}$. To see this at a place away from $p$ in $L(\zeta_{p^j})$, put $u=\min(v(X_j),v(Y_j))$ with integral normalization. One has $u\le0$, $p^{s-j}\mid u$, and

$$
 \prod_{b=0}^{p^j-1}(X_j+\zeta_{p^j}^{\,b}Y_j)=X_j^{p^j}+Y_j^{p^j}=1.

$$
At most one factor has valuation above $u$, because the roots of unity remain distinct modulo this place. Its excess must equal $-p^ju$. Every ratio of two displayed factors therefore has valuation divisible by $p^s$, including at all original denominators. At $p$ the original cross ratios and their complements are units and the residues satisfy $\bar X_j+\bar Y_j=1$ by the injectivity of Frobenius. Every factor in the displayed product is a unit there. Conjugating and multiplying proves the claim upstairs. Ramification indices down to $K_j$ divide three, which is prime to $p$. This proves the claim in $K_j$ as well.

For $j>1$, taking the product over the $p$ conjugates above $j-1$ gives

$$
       \mathrm N_{K_j/K_{j-1}} D_j=D_{j-1},\qquad
       \mathrm N_{K_j/K_{j-1}}\mathfrak d_j=\mathfrak d_{j-1}.        \tag{3}

$$
Indeed the $p$ factors in the numerator of $Z_j$ have product $X_j^p+\zeta_{p^{j-1}}Y_j^p=X_{j-1}+\zeta_{p^{j-1}}Y_{j-1}$; the denominator works with the inverse root, and the independent alternating operation commutes with this product. Uniqueness of a root ideal in the torsion-free group of fractional ideals proves the second equality, with no factor over $p$.

Write $a_{j,m}=e_m[\mathfrak d_j]$. The first-digit theorem, applied to exactly this alternating product at the bottom level, gives $\operatorname{ord}(a_{1,m})=p^s$ for every $m\in\mathcal M_p$. Its unnormalized tame projector is a $p$-unit multiple of $e_m$ on this ideal class. The norm in (3) commutes with $e_m$.

## Injectivity of extension of ideals on the required signs

Let $j\ge2$ and let $G=\Gamma_j$. The kernel of extension of ideals $\mathrm{Cl}(K_1)\to\mathrm{Cl}(K_j)$ injects into $H^1(G,\mathcal O_{K_j}^\times)$. Explicitly, if $\mathfrak b\mathcal O_{K_j}=(z)$, the cocycle is $g\mapsto g(z)/z$. If it is a coboundary then, on dividing $z$ by a global unit, one obtains a generator in $K_1$; extension of fractional ideals is injective, so $\mathfrak b$ was principal. This map respects the actions of $\iota,c$.

In a CM field $K_j$, complex conjugation acts trivially on the units modulo the roots of unity: $u/\bar u$ is a unit all of whose conjugates have absolute value one, hence a root of unity. The long exact sequence of unit cohomology therefore shows that the $c$-minus part of $H^1(G,\mathcal O_{K_j}^\times)$ is the image of the $c$-minus part from the roots of unity. Here $G$ is a $p$-group, so this cohomology is $p$-primary and the sign idempotents are exact. Roots of order prime to $p$ make no contribution. All the $p$-primary roots in $K_j$ are in its cyclotomic factor (indeed they are exactly $\mu_{p^j}$ by degree). Thus $\iota$ acts trivially on their cohomology. The simultaneous $(c-,\iota-)$ piece of the capitulation kernel vanishes. In particular the extension of $a_{1,m}$ still has exact order $p^s$ in $K_j$.

## The regular representation

Give $R_j=(\mathbf Z/p^s)[G]$ its natural action on the $p^s$-torsion of the class group, and put $N_G=\sum_{g\in G}g$ in the group ring. In additive notation (3) gives

$$
       N_G a_{j,m}=\operatorname{ext}_{K_j/K_1}(a_{1,m}),\qquad
       p^{s-1}N_G a_{j,m}\ne0.                                    \tag{4}

$$
The finite commutative ring $R_j$ is local. If $g_0$ is a generator of $G$, its maximal ideal is $(p,g_0-1)$, since the reduction modulo $p$ identifies with $\mathbf F_p[T]/T^{|G|}$ by $T=g_0-1$. The maximal ideal is nilpotent. Its annihilator (the socle) is precisely the one-dimensional $\mathbf F_p$-space spanned by $p^{s-1}N_G$: annihilation by $p$ makes every group-basis coefficient a multiple of $p^{s-1}$, and invariance under the generator makes them all equal. Any nonzero ideal contains a nonzero socle element, by multiplying by successive powers of the maximal ideal up to the last nonzero product. Equation (4) shows that the annihilator of $a_{j,m}$ in $R_j$ is zero. This proves the injection from a copy of $R_j$. For $j=1$ it is just the order computation. The tame idempotents for different $m\bmod p-1$ are orthogonal, giving the direct sum in (2).

## What this tests

Any integral ordinary class-group annihilator projected to the indicated tame component must vanish coefficient by coefficient in $(\mathbf Z/p^s)[\Gamma_j]$. In particular its value vanishes modulo $p^s$ under every specialization of $\Gamma_j$ into a unit group over $\mathbf Z/p^s$. This is stronger than just evaluating its augmentation. At depth one (2) reproduces the first-digit result. For $s\ge2$ the exact norm (3) together with injectivity on the simultaneous negative signs is what detects all $p^{j-1}$ independent directions. This still permits large class numbers for the moving field $k(\zeta_{p^j})$; it is a necessary condition on an actual global Fermat lift.

## Full depth in the two real quadratic class numbers and their fundamental units

Retain (1). Put $d=\operatorname{disc}k>0$. The quadratic field $k$ is unramified and inert at $p$. Normalize $v_p(p)=1$ in its unramified quadratic completion. Write $\varepsilon_H>1$ for a fundamental unit and $h(H)$ for the ordinary class number of a real quadratic field $H$. The following bound uses the entire Fermat exponent:

$$
       s\le v_p h(k)+v_p(\varepsilon_k^{\,p^2-1}-1)-1.                 \tag{5}

$$
If $p\equiv5\bmod12$, put $k'=\mathbf Q(\sqrt{dp})$. Normalize $v_{\mathfrak p}$ to have value group $\mathbf Z$ at its ramified place, so $v_{\mathfrak p}(p)=2$. Simultaneously one has

$$
       s\le v_p h(k')+
               \frac{v_{\mathfrak p}(\varepsilon_{k'}^{\,p-1}-1)-1}{2}.
                                                                         \tag{6}

$$
At $s=1$ these recover the two real quadratic alternatives of the [first-digit theorem](R2119-a-relative-ideal-class-from-the-original-fermat-coordinates-over-the-real-quadratic-resolvent.md). For the decomposition of a genuinely attained $p^a$ into its ordinary Kummer and Fermat parts, (5), (6) apply to the Fermat part. For example, if the relevant projected ordinary annihilator at the other end bounds $a-s$ by $d_A$, then $a\le d_A+$ the right side of (5), and also with (6) whenever applicable. The proof of (5), (6) uses the actual global roots in (1).

Write $\chi_d$ for the primitive quadratic character of $k$. Take $\chi=\chi_d$, or in the second case $\chi'=\chi_d(\cdot/p)$. Both are primitive even quadratic characters; their conductors are $d$ and $dp$, respectively. Their two corresponding tame characters in (2) are $\chi_d\widetilde\omega$ and $\chi_d\widetilde\omega^{1+(p-1)/2}$. The presence of the second individual character for $p\equiv5\bmod12$ is the explicit quadratic moment in §5 of the first-digit theorem.

**An integral congruence from the ordinary class group.** Choose a positive odd integer $c_0$ coprime to $dp$, with $c_0\equiv1\bmod p$ and $\chi_d(c_0)=-1$, by the Chinese remainder theorem. It has character value $-1$ for either choice of $\chi$. Write $M=dp^s,\ K_s=k(\mu_{p^s}),\ V=\mathbf Q(\mu_M)$. For $v$ prime to $M$, let $\sigma_v$ be the automorphism taking $\zeta_M$ to $\zeta_M^v$. The classical integral Stickelberger theorem says that the following element annihilates the ordinary ideal class group of $V$:

$$
 (c_0-\sigma_{c_0})\,\frac1M\sum_{v}v\sigma_v^{-1}
       =\sum_v\left\lfloor\frac{c_0v}{M}\right\rfloor \sigma_v^{-1}.
                                                                         \tag{7}

$$
Here and below sums over units modulo $M$ use representatives from $1$ to $M-1$. For the identity, the coefficient from $\sigma_{c_0}$ is the least positive representative of $c_0v\bmod M$, divided by $M$. See [C. Greither, *Fitting ideals in number theory and arithmetic*, Theorem 1](https://doi.org/10.1365/s13291-021-00233-5).

The image of the ideal norm $\mathrm{Cl}(V)\to\mathrm{Cl}(K_s)$ contains every nontrivial tame character component of its $p$-primary group. Indeed the ordinary Hilbert class field $H_s$ of $K_s$ is Galois over $\mathbf Q$. The cokernel of the norm identifies by Artin reciprocity with $\operatorname{Gal}(H_s\cap V/K_s)$. Explicitly, a class acting trivially on the intersection is represented by a prime splitting completely in $V/K_s$: use Chebotarev in $H_sV/K_s$ with the prescribed actions on $H_s$ and $V$. Such a prime is the norm of a prime of $V$, and the reverse inclusion is the norm compatibility of Artin symbols. The intersection is abelian over $\mathbf Q$, so the whole Galois group acts trivially by conjugation on this cokernel. This argument applies also if $p\mid[V:K_s]$.

Consequently the projection of (7) annihilates (2). The faithful regular module at $j=s$ makes that projection zero **in the group ring** modulo $p^s$ on each displayed tame component. Use the ring homomorphism on the wild variable induced by the restriction of the cyclotomic character $\Gamma_s\to(\mathbf Z/p^s)^\times$. Together with the indicated tame character this specializes $\sigma_v$ to $\chi(v)v\bmod p^s$. Thus

$$
              \sum_v\chi(v)v^{-1}
                    \left\lfloor c_0v/M\right\rfloor=0\bmod p^s .       \tag{8}

$$
Choosing just the augmentation on $\Gamma_s$ would replace $v$ with its Teichmüller part.

**The measure and its moments.** Put $M_i=dp^i$ and $\mathcal X=\varprojlim_{i\ge1}(\mathbf Z/M_i)^\times$. Write $v_p^\circ$ for the $p$-adic unit coordinate of a point of $\mathcal X$. On the residue class with representative $v\bmod M_i$ put

$$
       \mu(v\bmod M_i)=\left\lfloor c_0v/M_i\right\rfloor
                                         -(c_0-1)/2.

$$
These integers form a bounded $\mathbf Z_p$-valued measure. Indeed, for $v+aM_i,\ 0\le a<p$, the $p$ residues of $c_0a\bmod p$ permute the full residue system, giving sum of floors $\lfloor c_0 v/M_i\rfloor+(c_0-1)(p-1)/2$. Modulo $p^s$ the integral $I=\int_{\mathcal X}\chi(v)(v_p^\circ)^{-1}\,d\mu(v)$ equals (8). The centering term vanishes there: holding the residue modulo $p^s$ fixed and summing over $(\mathbf Z/d)^\times$ gives zero by $\chi_d\ne1$.

Here is a direct computation of this integral at weight one. For an integer $n\ge2$ divisible by $p-1$, write $q_v=\lfloor c_0v/M_i\rfloor$, $r_v=c_0v-M_iq_v$. The $r_v$ permute the units modulo $M_i$, and $\chi(r_v)=\chi(c_0)\chi(v)$. Expanding $(c_0v)^n-r_v^n$ modulo $M_i^2$, multiplying by $\chi(v)$, and summing gives

$$
 n c_0^{n-1}\sum_{v}\chi(v)v^{n-1}q_v
 = (c_0^n-\chi(c_0)^{-1})\,M_i^{-1}\sum_v\chi(v)v^n
       + O_p(M_i).

$$
The error has $p$-adic valuation at least $i$ for fixed $n$. Also $\sum_v\chi(v)v^{n-1}\to0$ $p$-adically: at any fixed precision, summing by the residues at that precision repeats each residue $p^{i-O(1)}$ times. Thus the centering has zero limiting contribution. If $f_\chi$ is the conductor of $\chi$, the Bernoulli polynomial power-sum identity, grouped by residues modulo $f_\chi$, gives

$$
 \lim_{i\to\infty}M_i^{-1}\sum_{0\le v<M_i}\chi(v)v^n
  =f_\chi^{n-1}\sum_{v=1}^{f_\chi}\chi(v)B_n(v/f_\chi)=B_{n,\chi}.

$$
In fact in each progression this is the constant term in $M_i/f_\chi$ of its normalized power-sum polynomial. The character vanishes on nonunits at the primes of $d$. Removing multiples of $p$ multiplies this limit by $1-\chi(p)p^{n-1}$, as follows by substituting $v=pu$; when $p\mid f_\chi$ such terms already vanish. We conclude that

$$
 \int_{\mathcal X}\chi(v)(v_p^\circ)^{n-1}d\mu(v)
  =(c_0-\chi(c_0)^{-1}c_0^{1-n})
          (1-\chi(p)p^{n-1})B_{n,\chi}/n .

$$
Let $n=(p-1)p^i\to0$ in $\mathbf Z_p$. The powers in the integrand converge uniformly to $(v_p^\circ)^{-1}$. Kubota–Leopoldt interpolation at $1-n$, followed by continuity for the nontrivial even character $\chi$, now gives

$$
                       I=-2c_0L_p(1,\chi).

$$
All limits just used are for fixed fields and $p$; integrality of the measure preserved the full precision in (8). Hence $v_p L_p(1,\chi)\ge s$.

Finally, the real quadratic $p$-adic class number formula, with $\varepsilon$ a fundamental unit of the real quadratic field of fundamental discriminant $f=f_\chi$, gives up to the choice of signs

$$
          L_p(1,\chi)= (1-\chi(p)/p)\,
                    \frac{2h(\mathbf Q(\sqrt f))}{\sqrt f}\log_p\varepsilon.

$$
For the normalization, Dirichlet's real quadratic formula and the archimedean circular-unit identity identify the circular unit with $\varepsilon^{\pm2h}$ up to torsion. The $p$-adic circular-unit formula has the same Gauss-sum factor and precisely the indicated Euler factor, including when $p\mid f$. See [S. Dasgupta, *Factorization of $p$-adic Rankin $L$-series*, §§3.1, 4.2–4.3, especially (40)–(42)](https://sites.math.duke.edu/~dasgupta/papers/Factorization.pdf#page=18).

For $f=d$, $\chi(p)=-1$, the Euler factor has valuation $-1$, and the logarithm has valuation $v_p(\varepsilon^{p^2-1}-1)$. This proves (5). For $f=dp$, the Euler factor is one, $v_p(\sqrt{dp})=1/2$, and $v_p(\log_p\varepsilon)=v_{\mathfrak p}(\varepsilon^{p-1}-1)/2$. The logarithm is an isometry on these principal units since $p>3$ and the ramification index is two. Its value is anti-invariant under the quadratic involution, since the norm of $\varepsilon$ is a sign, so the numerator in the fraction in (6) is even. This proves (6) without a bound on either moving class number or an assumption on either fundamental unit.

## Relation to the earlier real pole-unit budget

The [real pole-unit and circular-unit budget](R2119-the-own-prime-depth-of-real-pole-units-and-circular-unit-budgets.md) already measures an ordinary quadratic class number together with the exact local depth of its fundamental unit. Its quadratic field is $\mathbf Q(\sqrt{J(J-1728)})$ and its original nonintegral consumer requires a genuine pole where $432$ is not a local $p$-th power. Here the two fields are the original two-division sign field $k=\mathbf Q(\sqrt{J-1728})$ and, in the indicated congruence class, $k'=\mathbf Q(\sqrt{p\,\operatorname{disc}k})$. The new source is the norm-compatible system of actual alternating Fermat root ideals, without that pole-witness hypothesis. The classical quadratic class number formula itself is a prior input.

The [two-special-value budget](R2119-two-special-values-for-the-full-original-legendre-power-index.md) already controls the unrooted exponent by its genuine ordinary projected annihilator and the rooted exponent by the tame components at $k(\zeta_p)$. The present theorem retains every wild group-ring coefficient and then specializes to the full cyclotomic character. At $s=1$ the two quadratic tests remain the already proved first-layer tests. The additional information is the faithful module at all $j\le s$ and the exact depth bounds (5), (6). None of these statements presumes a uniform upper bound for moving class numbers or local unit depths, and they do not settle absolute Serre uniformity.
