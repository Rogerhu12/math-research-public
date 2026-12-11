# R2156 — Pruning single-division characters and disjointness at every proper residual index

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-pruning-single-division-characters-and-disjointness-at-every-proper-residual-index.md)。以下保留全部证明正文。

# Pruning single-division characters and disjointness at every proper residual index

Use the fixed curves $E:y^2=x^3+65$ and $E':y^2=x^3+8125$, the fields $K=\mathbf Q(\sqrt{-3})$, $B=K(\sqrt5)$, and the usual rational primary coranks $u,u'$ from [R2151](../notes/2026-12-11-two-rank-two-quadratic-twists-and-a-rational-norm-obstruction-independent-of-the-full-cyclotomic-pro-p-tower.md). For an ordinary $p=\pi\bar\pi$ put $F_1=B(E[\pi])$, $F_2=B(E[\bar\pi])$, and $F=F_1F_2$. Assume $u+u'>0$. Use $\lambda=11/2$ if both coranks are positive and $\lambda=5/2$ otherwise. Set $t=1/\lambda$.

**Theorem.** At each sufficiently large ordinary $p$ one can select the fields $L,T,S^0$ of R2151, still with rational norm obstruction $C$ of $p$-rank at least $\eta\lambda^{p-1}-O_B(p)$ for fixed $\eta>0$, as follows. There is $M=O(\log p)$ for which every pair of Galois extensions $W/B$ and $\Omega/B$, with $W/B$ finite of degree prime to $p$, $W\subset\Omega$, and $\Omega/W$ pro-$p$, satisfies
$$
 [F_i:F_i\cap W]\ge M\quad(i=1,2)
 \quad\Longrightarrow\quad S^0\cap\Omega=F\cap W.                 \tag{1}
$$
Outside a set of ordinary $p$ of relative density zero, the same fields can be chosen with the threshold in (1) replaced by **two**. The exceptional set in this improvement is independent of the unknown coranks. More precisely, on each interval $[X,2X]$ all but $O((\log X)^2\log\log(3X))$ ordinary primes satisfy the class-group vanishing used below. The density claim refers to ordinary primes satisfying an explicit independent arithmetic condition and then, at each of those primes, assumes $u+u'>0$.

For rational Frobenius conditions in finite $\mathbf Q$-Galois layers of $\mathbf Q$-stable auxiliary fields satisfying (1), the relative frequency of each obstruction value in each compatible locally admissible class remains $1/|C|$. Thus finite conditions in the compositum are allowed as long as the prime-to-$p$ residual field of that compositum satisfies (1). In fact one may simultaneously impose conditions in any collection of individually admissible towers, even when the compositum of their residual fields contains $F$, as proved below. The result places no restriction on the rank, depth, or ramification of the pro-$p$ extensions.

## Actual group generators of a prescribed character and depth

Suppose a finite group $A$ of order prime to $p$ acts on a pro-$p$ group $V$, and $\chi:A\to\mathbf Z_p^\times$ is a character. In an $A$-stable pro-$p$ quotient, an element satisfying $\sigma(x)=x^{\chi(\sigma)}$ for all $\sigma$ lifts to an element satisfying the same identities in $V$. For finite $V$ refine the kernel by an $A$-stable series with successive layers central elementary abelian in the corresponding quotients. For example use the intersections with the lower exponent-$p$ central series of $V$. The set maps $v\mapsto\sigma(v)^{\chi(\sigma)^{-1}}$ form an action, because group homomorphisms commute with integral $p$-adic powers of a single element. In each central lifting fiber the action is affine on a vector space with linear part $\chi^{-1}\sigma$. Averaging an orbit with total coefficient one gives a fixed lift. This proves finite lifting. For a profinite quotient, finite $A$-stable quotients of $V$ have compatible nonempty systems of closed lifting constraints. Compactness gives a lift satisfying all constraints at once.

Take $G_1$ from the single ordinary division field in R2151, over $F_1$, with operator group $\Xi_1=\Delta_1\times\mathrm{Gal}(B/K)$, where $\Delta_1=\mathbf F_p^\times$. All its residual characters lift to one-dimensional $\mathbf Z_p^\times$-characters. Write $\psi$ for the first character of $\Delta_1$ and $m=p-1$. In the weighted group algebra of R2151 the character $\psi^i$ has letter weight $i$ for $1\le i<m$; the trivial $\Delta_1$-character is absent from the Frattini module. Choose $M=\lceil2\log_\lambda p\rceil$, increasing the lower bound on $p$ so $2<M<m$. Let $D_M$ be the kernel of $G_1$ in the units of its augmented group algebra truncated at weights $\ge M$.

Every elementary abelian layer of the image group induced by successive augmentation weights $n<M$ embeds $\Delta_1$-equivariantly into the degree-$n$ graded vector space. Only character $\psi^n$ occurs there, since every word of weight $n$ has that character. Semisimplicity, applied to this filtration on the Frattini quotient of the image, shows that every $\psi^i$-component with $i\ge M$ maps to zero in that quotient. Hence it belongs to the image of $D_M$ in $G_1/\Phi(G_1)$. Choose a $\Xi_1$-eigenbasis of all these components and use the lifting lemma on $D_M$ to lift each basis element to a genuine power-eigen group element. Its translates are powers of itself. Imposing a single actual group relation for each lift therefore gives a $\Xi_1$-stable quotient. Each relator has weight at least $M$. With $d(G_1)=O_B(p)$ their aggregate Golod–Shafarevich cost is $O_B(p)t^M=o(1)$. The strict margin of R2151 survives after decreasing $\eta$, the first-character directions survive, and the only Frattini characters left have exponents below $M$.

Apply the fixed-point relation argument and finite cohomology descent of R2151 to this pruned group. This yields $L_1/K$ Galois with the same lower bound for $\dim H^2(H_1,\mathbf F_p)^{\Xi_1}$, where $H_1=\mathrm{Gal}(L_1/F_1)$. Its Frattini characters are a subset of those retained. Form the conjugate $L_2$ and the rational $L,T,S^0$ exactly as in R2151. The local inertia, two-factor independence, centrality of $C=\mathrm{Gal}(S^0/L)$, and knot lower bound all carry over.

## The residual index and the common field

Put $Z=F\cap W$. Then $S^0\cap W=Z$, since every prime-to-$p$ quotient of $\mathrm{Gal}(S^0/B)$ kills its normal $p$-subgroup over $F$. For $D=S^0\cap\Omega$ we have $D\cap W=Z$ and $D/Z$ is a $p$-extension, by restriction of $\mathrm{Gal}(DW/W)$. Take the lifted product complement $\Delta_1\times\Delta_2$ over $B$ in R2151. Its subgroup mapping trivially on $Z$ must act trivially on $D$ because its order is prime to $p$. Its projection onto $\Delta_i$ has order
$$
                      b_i=[F_i:F_i\cap W].
$$
Indeed it is the image of $\mathrm{Gal}(F/Z)$ on $F_i$.

In $\mathrm{Gal}(D/B)$ each element of that projection on the $i$-th side equals the inverse of an element from the other cyclic factor. The opposite factor centralizes the preimage of $H_i$ in the $p$-kernel, by the coprime central lifting argument of R2151. After further quotienting by the image of $C$, this $b_i$-subgroup consequently centralizes the entire image of $H_i$. The latter's Frattini module is a quotient of the original $H_i$ Frattini module. If none of the retained exponents is a multiple of $b_i$, its fixed subspace under that cyclic group is zero. Thus the image of $H_i$ in the quotient by the image of $C$ is trivial. Applying this on both sides makes the full $p$-kernel on $D$ central. A nonzero central $p$-kernel would give an abelian quotient over $B$ of order $p$ by the complement decomposition, impossible because inertia is prime to $p$ and $p\nmid h(B)$. Therefore $D\subset F$; since $D/Z$ is a $p$-extension and $F/B$ has prime-to-$p$ degree, $D=Z$. This proves (1), and in fact proves it whenever neither $b_i$ divides a retained exponent on its side. The Chebotarev assertion follows from linear disjointness over $Z$ and the central Frobenius parameterization in R2151.

## Two fixed translated Robert functions detect the intermediate characters

We give the arithmetic input that reduces $M$ to two on a density-one set. Write $\varphi$ for the fixed algebraic Hecke character of $E/K$, reserving $\psi$ for its residual connected character. Choose once and for all a principal modulus $(f)$ divisible by the conductors of $\varphi$ and of the quadratic character $\tau$ of $B/K$. Take $f$ divisible by at least two distinct primes and large enough to distinguish the six units. Put $D_0=K((f))$, the ray class field of that modulus, $A=\mathrm{Gal}(D_0/K)$, and choose the old primitive $f$-torsion point $S$ corresponding to $\Omega_E/f$ for the period lattice $\Omega_E\mathcal O_K$.

Take a fixed principal split prime ideal $\mathfrak a$ prime to $6f$, distinct from its conjugate. Use the Robert theta quotient $\Theta_{\mathfrak a}$ on $E$ in Rubin's notation, with its twelfth-power normalization. The two fixed rational functions over $D_0$ are
$$
      R_e(Z)=\prod_{\sigma\in A}
              \Theta_{\mathfrak a}(S^\sigma+Z)^{\tau(\sigma)^e},
      \qquad e=0,1 .
$$
Here $Z$ is an elliptic-curve variable. Both functions are regular and nonzero at the origin: the old primitive torsion is outside the support of the theta quotient's divisor. With $\mathcal D$ the invariant derivation for the chosen algebraic differential, define
$$
       J_{i,e}=\left.\mathcal D^{\,i-1}
                         \left(\frac{\mathcal D R_e}{R_e}\right)\right|_{O}
       \quad(i\ge2).
$$
These are fixed algebraic numbers in $D_0$, independent of $p$.

**Nonvanishing.** At the complex uniformization, the Robert logarithmic derivative formula and its partial-ray identity give
$$
 J_{i,e}
 =12(-1)^{i-1}(i-1)!\, f^i
    \big(N\mathfrak a-\tau(\mathfrak a)^e\varphi(\mathfrak a)^i\big)
     \Omega_E^{-i}\,L_{(f)}(\bar\varphi^{\,i}\tau^e,i).
$$
To check the old character in this identity, index $S^\sigma$ by ideals $\mathfrak b$ in the ray classes, writing its complex coordinate as $\varphi(\mathfrak b)\Omega_E/f$. The first Eisenstein sum for that translate is $(f/\Omega_E)^i$ times the partial $L$-value for the class of $\mathfrak b$. Scaling the second lattice by the generator $\varphi(\mathfrak a)$ contributes $\varphi(\mathfrak a)^i$ and shifts the ray class to $\mathfrak a\mathfrak b$. The weighted sum over $\mathfrak b$ hence contributes the scalar $\tau(\mathfrak a)^{-e}=\tau(\mathfrak a)^e$ in that term. This is Rubin's class-by-class Proposition 7.15 after Theorem 7.13; the unweighted sum is Theorem 7.17. His proof by classes applies to every modulus divisible by the fixed conductor. [Rubin, *Elliptic curves with complex multiplication and the conjecture of Birch and Swinnerton-Dyer*, §§7.2–7.4](https://swc-math.github.io/aws/1999/99RubinCM.pdf)

For $i>2$ the $L$-value is in the absolutely convergent Euler-product region after unitary normalization. At $i=2$ it is at $1$ for a unitary Hecke character of nonzero infinity type, where Hecke's nonvanishing theorem applies. The finitely many suppressed local factors are nonzero. Equality of the two terms in the smoothing factor is impossible for $i>2$ by absolute values, and at $i=2$ would imply $\mathfrak a^2=\mathfrak a\bar{\mathfrak a}$ as ideals. Both jets are therefore nonzero for every $i\ge2$.

**Height.** There is a fixed constant $c$ such that $h(J_{i,e})\le c\,i\log(2i)$. After inverting finitely many rational primes, the elliptic curve is smooth, the chosen invariant derivation is integral, and all the fixed rational functions used here are regular units near its zero section. Repeated application of the derivation and evaluation show that $J_{i,e}$ is integral outside that fixed set. At each remaining place, complex or nonarchimedean, choose a fixed small disk in the local logarithm parameter around $O$ where $(\mathcal D R_e)/R_e$ is analytic and bounded. Cauchy's coefficient estimate, or the convergent-series coefficient bound at a finite place, bounds its $(i-1)$-st derivative by $(i-1)!$ times a fixed exponential at an archimedean place and by a fixed exponential at a finite place. There are only finitely many relevant places and two fixed functions. The claimed bound follows, including the positive numerator valuations by the product formula.

**The residue test.** Let $p$ be a sufficiently large split good prime, choose its connected prime $\pi$, and let $P$ be a primitive $\pi$-division point. The ray field $K((f)\pi)$ is $D_0K(E[\pi])$: the factors are disjoint by ramification, the CM reciprocity law puts them in the ray field, and the ray degree above $D_0$ is $p-1$ since no nonidentity unit is $1$ modulo $f$. The sum $S+P$ is a primitive $f\pi$-division point. The Robert value $\Theta_{\mathfrak a}(S+P)$ is a global elliptic unit in this ray field. Indeed scaling the lattice identifies it with the normalized Robert quotient at a primitive argument of conductor $(f)\pi$; primitive arguments give ray conjugates, and the modulus has more than one prime divisor. Norms of these values and their conjugates give elliptic units in $F_1$. More precisely $R_e(P)$ is a product or ratio of such norms, by grouping the factors over $\mathrm{Gal}(D_0/B)$, which fixes $P$. If one uses the definition with augmentation differences of Robert norms, apply $\delta-1$ for a generator $\delta$ of $\Delta_1$: this multiplies the chosen nontrivial residual character by the invertible scalar $\psi^i(\delta)-1$. The twelfth-power normalization introduces no large-prime factor. [Rubin, §§7–9](https://swc-math.github.io/aws/1999/99RubinCM.pdf) · [Oukhaba–Viguié, §4 and Remark 4.3](https://doi.org/10.4153/CMB-2011-173-1)

Complete at a prime of $D_0$ over $\pi$. The base completion is unramified over $\mathbf Q_p$. Adjoining $P$ gives a totally ramified extension of degree $m=p-1$ and the formal parameter $X(P)$ of a primitive division point is a uniformizer, by the ordinary height-one formal group (equivalently the valuation of a nonzero Lubin–Tate division parameter). Reduction of the local integer ring modulo $p$ is therefore $k[X]/X^m$, with $k$ the residue field. The formal logarithm through degree $m-1<p$ has integral coefficients at $p$ and linear coefficient one; it gives another variable $z$ in this truncated ring. The connected action of $\delta\in\Delta_1$ is exactly $z\mapsto\psi(\delta)z$. This is a finite jet identity of formal power series; evaluation of the full $p$-adic logarithm at a torsion point would not give a uniformizer.

For a local unit reduced in this ring, divide by its constant term and take the finite logarithm in the nilpotent ideal $(z)$. Its coefficient of $z^i$ is an additive homomorphism on units, kills all $p$-th powers, and transforms under $\Delta_1$ by $\psi^i$. For $R_e(P)$ the coefficient is $J_{i,e}/i!$ modulo the chosen prime, for $1\le i<m$, by substitution of the truncated formal exponential. The old operator group acts globally on $R_e(P)$ by the sign $\tau^e$ as a multiplicative exponent. No fixed local embedding of the old Galois group is required. Whenever $J_{i,e}$ is nonzero modulo the chosen prime for $2\le i<m$, the $(\psi^i,\tau^e)$ elliptic-unit projection is thus nonzero modulo $p$ in the global unit lattice. Failing to divide a local unit by its constant term would not give this coefficient homomorphism.

There is one free unit line for each nontrivial absolute character of $\mathrm{Gal}(F_1/K)=\Xi_1$ by Dirichlet, since $K$ is imaginary quadratic. There is no $\mu_p$ in $F_1$. A unit whose character projection is nonzero modulo $p$ generates this $\mathbf Z_p$-line. Rubin's finite Gras theorem identifies the orders of the $\mathbf Z_p$-character components of the class group and of the units modulo elliptic units. The hypotheses hold since $K$ has class number one and $p\nmid6[F_1:K]$. We obtain
$$
            J_{i,e}\not\equiv0\bmod\mathfrak P
       \quad\Longrightarrow\quad
            (\mathrm{Cl}(F_1)/p)_{(\psi^i,\tau^e)}=0 .
$$
The assertion uses individual $\mathbf Z_p$-characters, as supplied by the finite Gras theorem. Equality only after aggregating rationally conjugate characters would not suffice. [Rubin's theorem and the hypotheses in Oukhaba–Viguié, introduction](https://doi.org/10.4153/CMB-2011-173-1)

## Quantitative prime selection and the fixed index two

For each $2\le i\le Y$ and both signs, discard rational primes in $[X,2X]$ dividing the numerator of $J_{i,e}$ at any place of $D_0$ and discard the fixed old set. Each such prime contributes at least $\log X$ to the numerator logarithm, which is bounded by $[D_0:\mathbf Q]h(J_{i,e})$. Summation gives at most
$$
                   O\!\left(\frac{Y^2\log(2Y)}{\log X}\right)
$$
excluded primes for $2\le Y<X-1$. This estimate is uniform in $Y$. For $Y$ a sufficiently large fixed multiple of $\log X$, it gives the exceptional count in the theorem. For the stronger, unpruned class-group statement take $Y=\lfloor\sqrt X/\log X\rfloor$: at all but $O(X/\log^2 X)$ ordinary primes in this interval both signs vanish *in the actual single-division-field class group* throughout $2\le i\le Y$. The same holds for the other oriented slot by conjugation. These exceptional sets have density zero among ordinary primes by the prime number theorem for the fixed quadratic splitting condition.

At a prime passing the logarithmic-window test, all exponents $2,\ldots,M-1$ were absent before imposing any relations. After the high-character pruning only exponent one remains on either side. The argument proving (1) now works for every $b_i>1$ simultaneously, proving the fixed threshold two. The class-group and prime-selection argument assumes no nonvanishing or finiteness for the original Tate–Shafarevich groups. Their coranks enter only in the strict group-algebra inequality that supplies the norm obstruction. An arithmetic upper bound on that obstruction for infinitely many study primes is still needed.


## Simultaneous use of distinct prime-to-p residual fields

Let $W_j,\Omega_j$ be any family as in (1), where the residual-index condition holds for each $W_j$ individually. In the density-one version it suffices that each $W_j$ lacks both individual division fields. If $W_j/\mathbf Q$ is Galois and contains $B$, this is equivalent simply to $F\not\subset W_j$, since complex conjugation interchanges $F_1$ and $F_2$. Let $R$ be the compositum of $F$, the $W_j$, and any other Galois prime-to-$p$ extensions of $B$. Then
$$
                    S^0\cap\Big(R\prod_j\Omega_j\Big)=F.            \tag{2}
$$
This admits the simultaneous use of distinct prime-to-$p$ residual fields without requiring their compositum to satisfy the individual condition.

First treat finite layers, so $A=\mathrm{Gal}(R/B)$ has prime-to-$p$ order and the compositum $X=R\prod_j\Omega_j$ has group $Q\rtimes A$ over $B$. Its $p$-kernel $Q$ is a subdirect product of the groups $Q_j=\mathrm{Gal}(R\Omega_j/R)$. For each $j$, $\ker(A\to\mathrm{Gal}(W_j/B))$ in the chosen complement acts as the identity on $\Omega_j$: its image there has prime-to-$p$ order and lies in the $p$-kernel over $W_j$. Its action on $Q_j$ by conjugation is trivial since $Q_j$ is determined by restriction to $\Omega_j$. Thus all $A$-module constituents in an $A$-stable elementary abelian series of $Q_j$ factor through $\mathrm{Gal}(W_j/B)$.

Every simple $A$-module factor of any $A$-stable elementary abelian section of $Q$ must occur in a series for some $Q_j$. To verify this, take for each $Q_j$ a central elementary abelian series stable under $A$ and refine each vector-space layer into simple $A$-modules. The resulting series on the product restricts to a normal $A$-stable series on $Q$. Further intersection with the numerator of the section and projection to the section gives a filtration by subquotients of the original simple modules. The argument applies equally if the section is taken inside an $A$-stable quotient of $Q$.

Set $D=S^0\cap X$, so $D$ contains $F$. Since $S^0/F$ is a $p$-extension and $R/B$ has prime-to-$p$ degree, $D\cap R=F$ and $\mathrm{Gal}(D/F)\simeq\mathrm{Gal}(DR/R)$ is a quotient of $Q$. Divide this quotient by the image of $C$. A surviving nontrivial image of $H_i$ has a nonzero Frattini module, an $A$-stable elementary abelian section as above. Its constituents have the form $\psi_i^r$, inflated to $A$ through $\mathrm{Gal}(F_i/B)$, for an exponent $r$ retained in the pruning. Indeed the original complement action over $B$ acts on this Frattini space coordinate by coordinate, and any change of complemented lift has the same action there by inner conjugacy inside the product and its quotients. By the preceding paragraph this character must factor through $\mathrm{Gal}(W_j/B)$ for some $j$. That would require $[F_i:F_i\cap W_j]\mid r$, which the individual hypotheses exclude. Both images of $H_i$ therefore vanish modulo the image of $C$. The $p$-kernel on $D$ is now central, hence trivial exactly as in (1). This proves (2) in finite layers. The general case follows because the finite intersection with $S^0$ is contained in a finite compositum of finite Galois layers, enlarged on the prime-to-$p$ side to contain $F$ and the finitely many corresponding $W_j$.

For $\mathbf Q$-stable auxiliary composita, (2) gives the same exact uniform density on all compatible finite Frobenius conditions by the fiber product over $F$. Even adjoining the entire maximal Galois pro-prime-to-$p$ extension of $B$ on the auxiliary side leaves the central knot parameter independent in this sense.
