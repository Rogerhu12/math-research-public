# Ordinary class quotients at genuine poles throughout the original division tower

Fix a non-CM elliptic curve $E/\mathbf Q$ with an actual nonsplit Cartan normalizer prime $p>37$. Let $q$ be a prime with $d=-v_q(j(E))>0$. The original Tate comparison gives $p\mid d$, $q\equiv\pm1\bmod p$, and hence $q\ge 2p-1$. In this note $q$ is the torsion characteristic of the **CM target**. It need not be a nonsplit Cartan prime for the original curve.

For $c\in\mathbf Q^\times$ put $B_c:y^2=x^3+c$, $M=\mathbf Q(\zeta_3)$, $V_q=B_c[q]$ and $F_q=\mathbf Q(B_c[q])$. For every such $c$ we prove
$$
     F_q\not\subset \mathbf Q(E[\ell^\infty])
                    \qquad\text{for every rational prime }\ell.           \tag{1}
$$
The following full-power restriction is one consequence:
$$
 H^1(\mathbf Q,B_c[q^a])\ \hookrightarrow\
 \operatorname{Hom}_{\rm cont}\big(G_{\mathbf Q(E_{\rm tors})M^{\rm ab}},
                                     B_c[q^a]\big)
                          \qquad(a\ge1).                                  \tag{2}
$$
A stronger statement allows all $L^{\rm ab}$ of finite normal $L/\mathbf Q$ individually omitting $F_q$. Applied to the actual discriminant mark, (2) retains its unramified class quotients on **every** finite original division layer after adjoining the indicated CM torsion. Several genuinely occurring pole primes can be used at once.

## 1. Two independent rational torsion representations

First $\operatorname{Gal}(F_q/\mathbf Q)$ lies in the normalizer of the split or nonsplit Cartan supplied by $\mathcal O_M/q$. Its order is prime to $q$. It acts absolutely irreducibly. Inertia at $q$ fixes $M$ and has surjective determinant, so has an element of nonsquare determinant, necessarily a nonscalar of this Cartan. The two distinct geometric eigenspaces are exchanged by complex conjugation, which acts nontrivially on $\mathcal O_M/q$. This argument allows $q\mid c$ or $q$ in the denominator of $c$. In particular the residual image is nonabelian and solvable.

On the original side, the rational residual representation **at $q$** is surjective onto $\mathrm{GL}_2(\mathbf F_q)$. Indeed a potentially multiplicative curve is a quadratic twist of a Tate curve. At residue characteristic $q$ the semisimplified inertial diagonal characters have ratio the mod-$q$ cyclotomic character, of order $q-1$. There is therefore an inertia element with distinct rational eigenvalues whose ratio has order $q-1>5$; a quadratic twist does not change this ratio. This excludes all three exceptional projective images and the nonsplit Cartan normalizer, whose outer elements have projective order at most two and whose Cartan has no distinct rational eigenvalues. The Borel and split Cartan normalizer alternatives are excluded by the actual original prime $p>37$, by Lemos, [*Some cases of Serre's uniformity problem*, Theorems 1.3 and 1.4](https://doi.org/10.1007/s00209-018-2189-8). The classification of subgroups of $\mathrm{GL}_2(\mathbf F_q)$ now gives containment of $\mathrm{SL}_2(\mathbf F_q)$ and the rational determinant gives the full group. Since the kernel of reduction from the $q$-adic image is pro-$q$, any quotient whose order is prime to $q$ factors through this residual group. Its solvable quotients are abelian, by perfectness of $\mathrm{SL}_2(\mathbf F_q)$ for $q>3$. This already proves (1) for $\ell=q$.

We use also one small, fixed residual representation of the **original** curve. Let $H_3$ be the image on $E[3]$. Its projective action on the four lines contains the four-group of double transpositions. One can use the cube/noncube determination $D_8$ or $S_4$ in the original three-torsion result. Here is a direct argument sufficient for this note. Lemos excludes an invariant single line and an invariant unordered pair. Thus the action on four letters is transitive: the only intransitive orbit partitions contain a singleton or a pair. Its determinant, which under $\mathrm{PGL}_2(\mathbf F_3)=S_4$ is the sign, is surjective. A transitive subgroup of $S_4$ is one of $C_4,V_4,D_8,A_4,S_4$. The group $C_4$ still needs exclusion: were this the projective image, all its matrices would commute with the lift of a generating four-cycle, since every element would be a scalar times a power of it. The generating matrix has irreducible characteristic polynomial over $\mathbf F_3$, as the split torus in $\mathrm{PGL}_2(\mathbf F_3)$ has order two. Its centralizer is a nonsplit Cartan. Complex conjugation, with two distinct rational eigenvalues, cannot belong to that Cartan. The even subgroups $V_4,A_4$ are excluded by surjective determinant. Both remaining possibilities contain the full even four-group.

The preimage in $H_3$ of this four-group lies in $\mathrm{SL}_2(\mathbf F_3)$ and is a quaternion group of order eight. Indeed any lift of a nontrivial double transposition has determinant one and square $-I$, since in odd characteristic the only order-two matrix of determinant one is $-I$. Thus $-I$ belongs to $H_3$, and all three two-element fibers are present. This quaternion subgroup has scalar endomorphism ring even over $\overline{\mathbf F}_3$: choose two generators with commutator $-I$; the second swaps the two distinct eigenspaces of the first. Its conjugation action on $\mathfrak{sl}_2(\mathbf F_3)$ has no invariant vectors since the only commuting endomorphisms are scalars and $2\ne0$.

## 2. Eliminating the other prime-adic towers one at a time

For $\ell\ne q$, the restriction of the original $\ell$-adic representation to $I_q$ is a scalar quadratic character times a unipotent pro-$\ell$ group. This is the Tate representation, in which the $\ell$-adic cyclotomic character is unramified at $q$. In any finite quotient the inertia order divides $2\ell^b$ for some $b$. This restriction applies also to an additive quadratic twist of a Tate curve.

If $q$ is inert in $M$, its inertia on $V_q$ lies in $\mathbf F_{q^2}^\times$. Its determinant is the norm to $\mathbf F_q^\times$ and is surjective on inertia. The two-primary part of its order is therefore exactly $(q^2-1)_2\ge8$: in the cyclic quadratic-field torus a generator of the two-primary part of the norm image can only be the norm of a generator of the two-primary part of the torus. There is also a nontrivial odd part in the inertial image. On $B_1$ at inert $q>3$ reduction is good supersingular (the coefficient of $x^{q-1}$ in $(x^3+1)^{(q-1)/2}$ is zero), so its formal group has height two. In the normalized $q$-adic valuation every nonzero $q$-torsion parameter has valuation $1/(q^2-1)$. Indeed the series $[q](T)/T$ has constant term $q$, all intermediate coefficients through degree $q^2-2$ are divisible by $q$, and the coefficient of $T^{q^2-1}$ is a unit. All $q$-torsion specializes to zero. The Newton polygon, or Weierstrass preparation, gives this valuation. Even above the maximal unramified extension a field of definition of one such point has ramification index at least $q^2-1$. Inertia on $B_1[q]$ embeds in the Cartan of that same order and must fill it. Over the maximal unramified extension, which contains $\mu_6$, the change to $B_c$ uses a single sixth root. Accordingly the inertia image on $B_c[q]$ contains a subgroup of order at least $(q^2-1)/6$ obtained from the kernel of the twisting character on inertia; more precisely it contains the subgroup of sixth powers of the full cyclic torus. One of $q-1,q+1$ has two-adic valuation one and its odd part is at least $(q-1)/2>3$, so the sixth powers have nontrivial odd part. For odd $\ell$ the two-primary order already contradicts the original inertia bound $2\ell^b$, and for $\ell=2$ the odd part gives the contradiction.

If $q$ splits in $M$, we have $3\mid q-1$. The target determinant puts $\mathbf Q(\zeta_q)$ in $F_q$. Its total tame ramification of order $q-1$ at $q$ excludes every $\ell\ne q$ unless $\ell=3$ and $q-1=2\cdot3^b$. In this last case $b\ge 2$ since $q\ge2p-1$. We show that no abelian three-primary quotient of the original three-adic image can retain three-inertia of order greater than three at this $q$.

For this purpose put $G=\rho_{E,3^\infty}(G_{\mathbf Q})$, and for $n\ge1$ let
$$
 K_n=G\ \cap\ \mathrm{SL}_2(\mathbf Z_3)\
          \cap\big(1+3^nM_2(\mathbf Z_3)\big).
$$
The graded spaces $K_n/K_{n+1}$ embed by the leading coefficient in $\mathfrak{sl}_2(\mathbf F_3)$, equivariantly for $H_3$. In particular they are semisimple under the quaternion subgroup just identified, as eight is invertible in $\mathbf F_3$. There is no trivial quaternion constituent in $\mathfrak{sl}_2$ or in any of those submodules. A continuous homomorphism $G\to D$ with $D$ an abelian finite three-group therefore kills $K_1$. In detail, it kills $K_N$ by continuity for sufficiently large $N$; successive restrictions to $K_n/K_{n+1}$ are maps to an elementary abelian subquotient of $D$ with trivial conjugation action and are zero. This does not need a lift of the quaternion subgroup to a chosen $3$-adic finite subgroup. The three-primary part of the original Tate inertia at $q$ has determinant one and reduces to a unipotent of order at most three on $E[3]$, so its cube belongs to $K_1$. Its abelian three-primary image therefore has exponent at most three. The cyclic degree $3^b$ subfield of $\mathbf Q(\zeta_q)$ is totally ramified at $q$, contrary to $b\ge2$. This finishes the proof of (1).

## 3. Cohomological restriction and ordinary class groups on every level

Use the [normal-base criterion](./2026-12-08-the-normal-base-criterion-for-actual-residual-kummer-classes.md) with $V_q$, initially $X_0=F_q$. The original exceptional prime $p$ is **not** used as the coefficient characteristic in this step: since the order of $\operatorname{Gal}(F_q/\mathbf Q)$ is prime to $q$, inflation-restriction gives the required injection on $F_q$ for arbitrary rational residual cohomology classes. In the field
$$
 Z_q=F_q\prod_{\substack{L/\mathbf Q\ {\rm finite\ normal}\\ F_q\not\subset L}} L^{\rm ab}
$$
restriction on $H^1(\mathbf Q,V_q)$ stays injective. Every finite Galois layer of each $\mathbf Q(E[\ell^\infty])$ individually omits $F_q$, by (1), hence belongs to $Z_q$. Also $F_q\not\subset M$ because it is nonabelian over $\mathbf Q$. Consequently $Z_q$ contains $M^{\rm ab}$ and
$$
                X=\mathbf Q(E_{\rm tors})M^{\rm ab}\subseteq Z_q .
$$
All $B_c[q^\infty]$ are rational over $M^{\rm ab}$, as all CM endomorphisms are defined over $M$ and the linear representation there is of rank one over $\mathcal O_M\otimes\mathbf Z_q$. Thus the normal-base criterion gives all of (2), including over $Z_q$, and independent rational residual classes give the full joint homomorphism there. In particular if $S$ is a rational point primitive at $q$ modulo torsion, then over $X$ the field generated by its $q^j$-division points has Galois group $B_c[q^j]$ for every $j$. First use absolute irreducibility for the residual image; compatibility and Nakayama then lift it to all powers. Here $q\ge2p-1$ excludes rational $q$-torsion.

For the actual ordinary classes take
$$
 C=B_{-1728\Delta_E},\quad R=(c_4,c_6),\quad
 m=[\mathbf Q R\cap(C(\mathbf Q)/C(\mathbf Q)_{\rm tors}):\mathbf Z R],
 \quad n_q=\left\lfloor\frac{d-1}{6}\right\rfloor,\quad
 e_q=\max(n_q-v_q(m),0).
$$
Intersections in the content definition are in $C(\mathbf Q)\otimes\mathbf Q$. The point is nontorsion. Let $S_q\in C(\mathbf Q)$ satisfy $q^{v_q(m)}S_q=R$ and be primitive at $q$; rational torsion of order prime to $q$ permits this exact equality. For every $1\le j\le e_q$ the field $M(C[q^j],q^{-j}S_q)$ is unramified over $M(C[q^j])$ by [R2119, ordinary class quotients at the largest original pole, §1](../results/R2119-ordinary-class-quotients-at-the-largest-original-pole.md). Its proof uses local division of $R$ to depth $n_q$, unramified étale division of the possible ordinary local torsion correction for $S_q$, and prime-to-$q$ descent from the good model. We use the extension itself. By the preceding paragraph its degree over $X$ after base change is still $q^{2j}$.

Concretely, for every finite intermediate field
$$
                 M(C[q^j])\subseteq Y\subseteq X
$$
the compositum of the marked extension and $Y$ remains abelian, unramified and of degree $q^{2j}$ over $Y$. Indeed unramifiedness is preserved by base change at every finite place, and the translation image over $Y$ lies between the full image over $X$ and the same full group over the bottom field. All these fields contain $M$ and have no real places. Global class field theory gives an actual quotient of the ordinary $\mathrm{Cl}(Y)$ onto $C[q^j]$, with the natural conjugation action when $Y/\mathbf Q$ is normal. In particular this holds simultaneously on **all** $Y=M(C[q^j])\mathbf Q(E[t])$ for positive integers $t$, with no condition relating $t$ to $q$.

If $e_q>0$, the separate marked quotient constructed with $R$ at level $n_q$ has group $C[q^{e_q}]$ and all the primes above $q$ split. At every finite $Y$ between $M(C[q^{n_q}])$ and $X$ this splitting also persists, along with the full degree. To check the degree one may take a $q^{e_q}$-division of $S_q$; it is a $q^{n_q}$-division of $R$, and all choices differ by torsion already in $X$. Thus its translation image over $X$ is the full $C[q^{e_q}]$. If $e_q=0$ this particular quotient is trivial.

Finally take any finite list of distinct genuine poles $q_i$, depths $1\le j_i\le e_{q_i}$ and any $Y\subseteq X$ containing all $M(C[q_i^{j_i}])$. For finite $Y$ the same $\mathrm{Cl}(Y)$ surjects onto $\prod_i C[q_i^{j_i}]$: the individual unramified marked extensions retain their full degrees and have coprime orders. For example $Y=\mathbf Q(E[t])\,M(C[s])$ works for every $t$ and every $s$ divisible by $\prod_iq_i^{j_i}$. The field $X$ is the same for every pole. If $Q$ is the largest pole prime, the absolute constant $Z_0$ in [the same ordinary-class theorem, §2](../results/R2119-ordinary-class-quotients-at-the-largest-original-pole.md) gives $v_Q(m)\le Z_0+1$. Thus the genuine $Q$-rank-two quotient on every such finite base is present whenever $p\ge6Z_0+13$, including $j=1$; more generally the whole depth range $1\le j\le\lfloor(-v_Q(J)-1)/6\rfloor-Z_0-1$ is retained. No upper bound for these varying class groups follows from this persistence.
