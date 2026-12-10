# First higher norms of marked prime units and their cup products over split auxiliary layers

Put $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and use the split nonanomalous primes $p>7$, the marking $\mathfrak p=(\pi)$, the coefficient $T=T_{\mathfrak p}E$, $W=T^{-1}$, and $A=\mathbf Z/p^a$ of [the auxiliary separation theorem](2026-12-10-auxiliary-norm-one-prime-units-separate-the-full-ordinary-selmer-group.md). Put $\bar T=W(1)$ and $v_0=\pi/\bar\pi$. Write $[v]$ for the Kummer class with coefficients $A(1)$ of an element $v$. All choices of generators of principal primes in $K$ below give the same classes, since $\mu(K)=\mu_6$. The modulus $p^a$ is arbitrary.

We strengthen the auxiliary prime conditions in that theorem. Each oriented prime $\lambda\mid\ell$ in its separating array can be chosen with these additional properties:

* $\ell\equiv1\bmod p^a$. In the real cyclic subfield $D_\ell\subset\mathbf Q(\mu_\ell)$ of degree $p^a$ the prime $p$ splits completely.
* At $\lambda$, $v_0$ has primitive image under local reciprocity to $H_\ell=\operatorname{Gal}(KD_\ell/K)$. Choose a generator $\sigma$ and write $\operatorname{ind}_\lambda(v)\in A$ for its exponent in the image of $v$.

Let $L=KD_\ell$, and take the minus part for complex conjugation. An actual rank-one Rubin–Stark $p$-unit $\epsilon_\ell$ in $L$ has zero ordinary norm in additive notation. Its first higher norm is the restriction of the following class uniquely determined over $K$:
$$
 d_\ell=u\left(\operatorname{ind}_\lambda(v_0)[v_\ell]
              -\operatorname{ind}_\lambda(v_\ell)[v_0]\right),
 \qquad v_\ell=\lambda/\bar\lambda .                                  \tag{1}
$$
Here $\lambda$ also denotes a generator of the marked prime, and $u\in\mathbf Z_p^\times$ is the same unit for the same order and reciprocity conventions. Thus one can recover, with no division by $p$, all the separating differences $[v_{\ell_i}]-[v_{\ell_0}]$ from actual first higher norms and $[v_0]$. They retain the simultaneous local frames at the old places from the separation theorem.

When [the fixed opposite regulator](2026-12-10-a-fixed-motivic-class-for-the-opposite-selmer-ideal-and-two-nonzero-local-regulators.md) at $p$ is a unit, (1) also has a cup-product formula with **both factors over the same auxiliary field**. This applies to $31$ and $67$. Fix the integral global class $\eta\in H^1(K_S,W)$ by prescribing an integral generator at $\bar{\mathfrak p}$, where $K_S$ denotes Galois cohomology unramified outside $S=\{w:w\mid30p\}$. Choose one place of $L$ over $\bar{\mathfrak p}$. There is a unique $\eta_L$ with the corresponding local value at that place and zero at all other places above $\bar{\mathfrak p}$. Write
$$
 B_j=\operatorname{Cor}_{L/K}\left([\sigma^j\epsilon_\ell]\cup
                        (\eta_L\bmod p^a)\right).
$$
The two exact identities in $H^2(G_{K,S\cup\{\lambda,\bar\lambda\}},\bar T/p^a)$ are
$$
 \sum_{j=0}^{p^a-1} B_j=0,\qquad
 -\sum_{j=0}^{p^a-1} j B_j=d_\ell\cup(\eta\bmod p^a).                 \tag{2}
$$
At the auxiliary primes the local complexes for $\bar T/p^a$ are acyclic. Thus (2) is also an identity in the original $H^2(G_{K,S},\bar T/p^a)$. Its pairing with any original strict class uses these same summands and its restriction to $L$.

## Simultaneous choice of the auxiliary primes

The separation theorem uses elements $g,gz_i$ with residual CM eigenvalues $t,t^{-1}$, where $t$ generates $\mathbf F_p^\times$, and $z_i$ are commutators in the kernel of the full CM Tate representation. Their values in the upper triangular representations give the prescribed independent central coordinates, while their images in the entire abelianized Galois group coincide. We check the extra restrictions on $g$.

Put $K_\infty=K(E[p^\infty])$. Over $K$ the two ordinary inertia groups above $p$ have independent cyclotomic unit images in the two CM factors. The full Tate extension is abelian and contains every $\mu_{p^b}$. The Kummer classes of $p$ and $v_0$ are independent modulo $p$ over $K$: their valuation columns at the two split places are $(1,1)$ and $(1,-1)$. Restriction to $K_\infty$ is injective on their span. On the abelian quotient a central tame element acts on $\mu_p$ by a scalar different from $1$, so its $H^1$ with these coefficients vanishes by the central-element identity. On the kernel of the full Tate representation the two Kummer characters modulo $p$ are consequently independent. Lifting the two together gives a surjection onto $(\mathbf Z/p^a)^2$ by Nakayama.

Take the full CM image of $g$ to have Teichmüller coordinates $([t],[t]^{-1})$. This fixes $\mu_{p^a}$. Alter its lift in the Tate kernel to fix $p^{1/p^a}$ and act on $v_0^{1/p^a}$ through a primitive $p^a$th root of unity. Every $z_i$ fixes these two roots, because the two Kummer maps on that kernel are homomorphisms into an abelian group. Therefore the elements $g,gz_i$ satisfy the strengthened conditions simultaneously and keep the prescribed common ray class. Use finite quotients for Chebotarev after these assignments. The primes can be taken of degree one over $\mathbf Q$ and distinct from all previously selected rational primes. The first radical condition says that $p\bmod\ell$ is a $p^a$th power. The second gives primitive local reciprocity on units in the degree $p^a$ cyclotomic quotient at $\ell$, with either Frobenius convention. If an auxiliary prime-to-$p$ abelian old extension unramified above $p$ is also specified, it is disjoint from $K_\infty$ since the two inertia groups generate the full Tate image. The extra extensions over $K_\infty$ used for these residual upper triangular and Kummer assignments are pro-$p$. Thus an independent old Frobenius condition in such an extension can be retained.

## The two ranks of the same abelian Stark element

Use the tower $L/K/\mathbf Q$ and the rational sets $S'=\{\infty,3,p,\ell\}$, $T'=\{5\}$ in Burns–Kurihara–Sano. The sets of marked places are $V=\{p\}$ upstairs and $V'=\{p,\ell\}$ downstairs. Both split as required. The extension $L/\mathbf Q$ is abelian, and $\ell$ is totally ramified in $L/K$ at each of its two factors. The group $\mu(L)$ is $\mu_6$: the cyclotomic conductor divides $3\ell$, and the ramification index at $\ell$ is $p^a<\ell-1$, so $\mu_\ell$ cannot occur. Congruence to $1$ at the primes above $5$ kills the roots of unity. The residue groups there have orders prime to $p$, since their residue degrees are $2p^i$ and $5^{2p^i}\equiv25\pmod p$. Thus this congruence preserves the $p$-adic lattices.

Let $\epsilon_\ell$ be the minus projection of the rank-one Rubin–Stark element for $(L/\mathbf Q,S',T',V)$. At rank one the exterior bidual is the lattice itself: the integral group ring is symmetric over $\mathbf Z_p$, and the smoothed unit lattice is $\mathbf Z_p$-free, hence naturally equal to its group-ring double dual. Its norm vanishes by the extra split Euler zero at $\ell$ in the minus character downstairs (equivalently by the augmentation of the higher norm theorem). Valuations at $\ell$ are $H_\ell$-invariant by total ramification, so they vanish separately. The valuation module at $3$ is plus: complex conjugation is in the inertia group at $3$. Thus $\epsilon_\ell$ is a $p$-unit after tensoring with $\mathbf Z_p$.

The minus $p$-adic rank-two unit lattice downstairs has basis $v_0,v_\ell$. Indeed $h_K=1$ and exactly the prime pairs at $p$ and $\ell$ contribute minus divisors. The class of its rank-two Rubin–Stark element is $c\,v_0\wedge v_\ell$, with $c$ a fixed $p$-unit. Explicitly $L(0,\chi_{-3})=1/3$ and the smoothing factor at $5$ is $1+5$. Removing the two Euler factors contributes $\log p\,\log\ell$ at leading order. The equivariant regulator at the chosen places, evaluated at the minus character, has determinant of magnitude $4\log p\,\log\ell$. Hence $c=\pm1/2$ in these conventions.

Now use the published Corollary 5.17 of Burns–Kurihara–Sano with their Conjecture 5.4, proved here for every such abelian extension of $\mathbf Q$. In their notation $J_{\{\ell\}}=I(H_\ell)$ since $\ell$ is totally ramified in $L/K$. The norm is $\sum_j\sigma^j\epsilon_\ell\otimes\sigma^{-j}$ modulo $I(H_\ell)^2$, including its zero augmentation. The map $\nu$ in rank one is the inclusion of the bottom unit in the upper unit group on the graded term. The injection on $A$-valued Kummer classes also follows directly by inflation–restriction since $\mu_{p^a}(L)=1$. Identifying $\sigma-1$ with $1$ in $I/I^2\simeq A$ gives
$$
 -\sum_j j[\sigma^j\epsilon_\ell]=\operatorname{Res}_{L/K}d_\ell .
                                                                        \tag{3}
$$
The marked reciprocity map on a minus unit has minus evaluation $2\operatorname{ind}_\lambda(v)$: the conjugate unit is its inverse. Contracting the rank-two wedge by this map yields (1), up to the one fixed sign for the order of $p,\ell$ and Artin normalization. In particular $u=\pm2c$ is a unit. Inverting the separate unit coefficients $u\,\operatorname{ind}_\lambda(v_0)$ and subtracting at the two auxiliary primes gives the stated recovery of each $[v_{\ell_i}]-[v_{\ell_0}]$. This uses the underlying algebraic $v_0$. A regulator normalization which itself multiplies $[v_0]$ by a $p$-adic logarithm retains that scalar. [Burns–Kurihara–Sano, On zeta elements for $\mathbf G_m$, §§5.3–5.7 and Corollary 5.17](https://ems.press/content/serial-article-files/26320?nt=1).

## The second coefficient over the same upper field

Assume the opposite local regulator is a unit. Duality gives an acyclic global Selmer complex for $W/p$ with full condition at $\mathfrak p$ and zero condition at $\bar{\mathfrak p}$. The degree-zero and degree-three extremes vanish by the residual invariant checks. The residual complexes at each of $\lambda,\bar\lambda$ for $W/p$ are acyclic: the Frobenius eigenvalues are $t^{\mp1}\ne1$ and the residue cardinality is $1$ modulo $p$, so both invariants and invariants of the dual Tate twist vanish, and the local Euler characteristic is zero. The same calculation applies to $\bar T/p$. This allows enlargement of $S$ in these complexes.

Over $L$ use $A_b[H_\ell]$ and Shapiro on the global and local terms, for any $b\ge1$. The induced coefficient is $W/p^b\otimes A_b[H_\ell]$ with its regular action. Reduction by the maximal ideal $(p,I)$ of this local Artin ring recovers the acyclic residual Selmer complex just considered. Equivalently, filter $A_b[H_\ell]$ by powers of its maximal ideal: all successive quotients are sums of trivial residual modules and the local restriction cone is exact on triangles. This proves acyclicity over $L$ at every $b$. Passing to the inverse limit gives the localization isomorphism
$$
 H^1(G_{L,S\cup\{\lambda,\bar\lambda\}},W)
       \simeq \bigoplus_{w\mid\bar{\mathfrak p}} H^1(L_w,W).
$$
Every summand is canonically the local module downstairs, since $\bar{\mathfrak p}$ splits completely. This proves existence and uniqueness of $\eta_L$. In particular $\operatorname{Cor}_{L/K}\eta_L=\eta$ by the sum on the local coordinates. The argument works for composita of the displayed auxiliary $p$-extensions as well. Choosing compatible marked places gives compatible corestrictions of these upper classes.

Cup (3) with this upper class and apply the projection formula to obtain the second identity of (2); the first follows from the zero norm of $\epsilon_\ell$. The strict pairing is compatible with restriction and corestriction by Poitou–Tate duality. For unrestricted bottom classes one first forms the differences in (1) and uses their actual local primitives from the separation theorem. Individual upper $p$-units can have nonzero valuations above $p$.

Formula (2) identifies the measured first higher norm inside the cohomology of the original elliptic coefficient. It also shows what ordinary transfer sees in this construction: summing all the translates gives zero, while the first weighted sum contains the auxiliary divisor $v_\ell$ with a unit coefficient. The formula supplies neither an upper bound on the number of separating classes nor a nonzero specialization of the original generalized Beilinson–Flach or Kato class.