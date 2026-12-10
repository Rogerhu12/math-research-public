# The marked elliptic cup as a difference of two CM specializations of Kato's Siegel-unit class

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, $\mathfrak f=(90)$ and $p>7$ be an ordinary split nonanomalous study prime. Put $T=T_{\mathfrak p}E$, $W=T^{-1}$, $\bar T=W(1)$ and $S=\{v:v\mid30p\}$ with the Tate convention at infinity. Write $\psi$ for the character of $T$, $\alpha=\psi\bmod p$, $\omega_p$ for the residual cyclotomic character and $v_0=\pi/\bar\pi$, where $(\pi)=\mathfrak p$. Fix $s=91$ and assume $p\nmid s(s^2-1)(s^3-1)(s^5-1)$. Assume that the opposite regulator at $\mathfrak p$ is a unit, as proved for $p=31,67$ in [the fixed regulator computation](2026-12-10-a-fixed-motivic-class-for-the-opposite-selmer-ideal-and-two-nonzero-local-regulators.md). Let $\eta_K\in H^1(G_{K,S},W)$ be normalized by a local generator at $\bar{\mathfrak p}$. This global lattice is free of rank one and reduces onto the full $H^1$ at every $p^a$.

We realize $[v_0]\cup\eta_K$ in the original coefficient $\bar T$ by a norm-compatible family of integral Steinberg symbols. Each symbol is the difference of evaluations of the same Kato zeta element on two sets of CM sections of a modular curve. Each paired set of level structures belongs to the same geometric component. The comparison over the $S$-integers gives a cup against the actual generalized-Jacobian divisor of those sections.

## The inverse specialization of the original Robert units

Put $L_n=K(E[p^n])$ and $M_n=L_nK(E[90])$. Choose compatible generators $R_n,\bar R_n$ of the two primary CM lines in $E[p^n]$, and put $\mathcal A_n=[p^n]^{-1}\mathcal A$ **in $E[90]$**, where $\mathcal A$ is the original orbit of size 648. Set
$$
 u_n=\prod_{A\in\mathcal A_n}\theta_s(A+R_n+\bar R_n)\in\mathcal O_{L_n}^{\times}.
$$
The norm-normalized Robert function $\theta_s$ has divisor $s^2[O]-E[s]$. The Galois group of $L_n/K$ is the product of two copies of $(\mathbf Z/p^n)^\times$. At $\mathfrak p$ its inertia contains the full first Lubin–Tate unit quotient with trivial second coordinate. The roles are reversed at $\bar{\mathfrak p}$. Together the inertia groups generate the product, so $L_n$ is disjoint from the old field unramified at $p$. Degree and CM reciprocity identify $M_n$ with the ray field of modulus $\mathfrak f p^n$. The primitive composite-modulus Robert values are global units. Every $[p]$-preimage of a primitive pair of $p^n$-components for $n\ge1$ is primitive in both coordinates. Hence $N_{L_{n+1}/L_n}u_{n+1}=u_n$. [Kings, Theorem 4.2.2](https://arxiv.org/pdf/math/0003113). [Kato, §§15.4–15.5](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=137).

Let $\Delta=\operatorname{Gal}(L_1/K)$ and take the Teichmüller idempotent $e_\chi$ for
$$
                  \chi=\omega_p\alpha=\alpha^2\bar\alpha ,
                  \qquad \bar\alpha=\omega_p/\alpha.
$$
Kummer for $W_1$ uses precisely this character on functions, since $W_1(-1)$ has its inverse character. Here $H^2(G_{K,S},W_1)=0$. Indeed the opposite-regulator hypothesis gives the acyclic complex for $W_1$ with zero condition at $\bar{\mathfrak p}$, and the local unrestricted $H^2$ there vanishes by the nonanomalous dual-invariant gate. The localization triangle gives the assertion. Prime-to-$p$ descent and Kummer then give $e_\chi\operatorname{Cl}(\mathcal O_{L_1,S})[p^\infty]=0$. This also holds for the ordinary class group. The removed divisor modules have trivial $e_\chi$-part: both inertia characters at $p$ are nontrivial (the exponents are $2$ and $1$), and $\chi$ at the old inertia groups restricts to $\alpha$. The roots of unity of order $p$ are on the different character $\omega_p$. The complex places form a regular $\Delta$-orbit, so the ordinary unit lattice on this character has rank one by Dirichlet's theorem.

The finite Gras theorem for elliptic units now says that projected elliptic units generate this entire lattice. A single generator is $e_\chi u_1$. The conductor of $\chi$ is exactly $\mathfrak f p$: its old inertia image is faithfully preserved under reduction, and both tame factors at $p$ are nontrivial. A modulus missing any conductor exponent has zero $\chi$-contribution. From higher moduli the distribution sends Robert values to conjugates of the primitive-conductor value acted on by integral Euler factors. Different primitive marks are conjugate modulo global units. Changing smoothing ideals gives integral multiples of the primitive generator since the factor for $s$ is $s^2-s^3$ (in the inverse Frobenius convention $s^2-s^{-3}$), a unit under the stated exclusions. This uses the argument of [the inverse-character unit calculation](2026-12-10-the-inverse-character-robert-unit-and-the-opposite-selmer-obstruction.md) on the character $\omega_p\alpha$ of the full split Tate field. The argument uses the conductor on each inertia group and does not require $\chi$ to be faithful on all of $\Delta$. [Rubin, Theorem 3.3](https://doi.org/10.1007/BF01239508). [Oukhaba–Viguié, §4](https://arxiv.org/pdf/1102.0903).

Choose a compatible basis $w_n$ of $W(-1)/p^n$, fixed over $L_n$. Define
$$
    c_n=\operatorname{Cor}_{L_n/K}\big(\operatorname{Kum}_{p^n}(u_n)\otimes w_n\big)
                      \in H^1(G_{K,S},W_n).
$$
Reducing the basis and using the Kummer norm over $L_{n+1}/L_n$ gives compatibility with coefficient reduction, including at wild levels. Restriction of $c_1$ to $L_1$ equals $|\Delta|e_\chi\operatorname{Kum}(u_1)\otimes w_1$. It is primitive. The integral limit is therefore $b_p\eta_K$ for a **single** $b_p\in\mathbf Z_p^\times$. This establishes generation in the inverse specialization of the original units.

## One norm-compatible tame-kernel element at every level

Write the product of units in algebraic $K_2$ additively, and put $Z_n=\{v_0,u_n\}$. This belongs to $K_2(\mathcal O_{L_n}[1/p])$ and its $p$-primary image comes from $K_2(\mathcal O_{L_n})\otimes\mathbf Z_p$. The localization sequence has residue groups $k_v^\times$ of order prime to $p$ at all $v\mid p$; the preceding residue-field $K_2$ groups vanish. Transfers are compatible by the projection formula. The étale symbol is the product of the Kummer classes. Thus
$$
       \operatorname{Cor}_{L_n/K}\big(r_{\mathrm{et},n}(Z_n)\otimes w_n\big)
                =b_p[v_0]\cup\eta_{K,n}
                \quad\text{in }H^2(G_{K,S},\bar T_n).                \tag{1}
$$
Using $T(-1)$ in place of $W(-1)$ in the same construction gives the cup against the correspondingly smoothed original Robert specialization on $T$. Its coefficient character is $\bar\psi^{-1}$. The basis character in (1) differs from it by precisely $\psi^{-2}$.

The $S$-integer group in (1) matters. At the places in $S$ the unrestricted local $H^2(K_v,\bar T_n)$ vanishes by duality and the gates on $H^0(K_v,T_n)$. Elsewhere the class is unramified. After restriction to a field splitting the coefficients and $\mu_{p^n}$ the resulting *field* Brauer class is zero by the local-global theorem. The $S$-integer Picard contribution survives as a possible target of (1).

## Two partial norms and the CM points

At the origin $\theta_s(z)=Cz^{s^2-1}(1+O(z))$ in the additive coordinate. The identity $\prod_{D\in E[\pi^j]}\theta_s(z+D)=\theta_s(\pi^jz)$ shows that the product at all nonzero points of $E[\pi^j]$ is $(\pi^j)^{s^2-1}$. Divide by the product at $j-1$ and do the same at $\bar\pi$. This gives
$$
       \prod_{t\in(\mathbf Z/p^n)^\times}\theta_s([t]R_n)=\pi^{s^2-1},
       \qquad
       \prod_{t\in(\mathbf Z/p^n)^\times}\theta_s(-[t]\bar R_n)=\bar\pi^{s^2-1}.
                                                                    \tag{2}
$$
The two separate axis norms avoid the extra degree of the opposite axis in the full-field norm. That extra degree need not be invertible.

Put $m=p^n$, $N=90m$ and work first over $M_n$. Write $z^{s,s}_{m,N}$ for Kato's smoothed integral zeta element on $Y(m,N)$, the product of the two Siegel units of the universal sections. With $D_A=A+R_n+\bar R_n$ use the two CM sections
$$
          P^+_{A,t}=(E,[t]R_n,D_A),\qquad
          P^-_{A,t}=(E,-[t]\bar R_n,D_A).
$$
The first marker has order $m$, the second has order $N$, and their primary components at $p$ form a basis. The Weil-pairing labels are equal:
$$
 e_m([t]R_n,[90]D_A)=e_m(R_n,\bar R_n)^{90t}
                     =e_m(-[t]\bar R_n,[90]D_A).
$$
Thus the two points lie on the same geometric component of the modular curve. The moduli evaluation of the smoothed Siegel units and (2) give
$$
 (s^2-1)Z_n|_{M_n}
      =\sum_{A\in\mathcal A_n}\sum_{t\in(\mathbf Z/m)^\times}
       \big((P^+_{A,t})^*-(P^-_{A,t})^*\big)z^{s,s}_{m,N}.           \tag{3}
$$
Indeed the two products in (2) pair bilinearly with the product defining $u_n$. This also proves (3) on the integer base with $6Ns$ inverted, where the universal units and CM sections extend. To use (3) for (1), first corestrict over $M_n/L_n$ in the enlarged $S$-integer group and divide by $[M_n:L_n]=648$, a $p$-unit. Tensor by $w_n$ and corestrict from $L_n$ to $K$. It is over $K$, with the resulting coefficient $\bar T_n$, that adding $7,13$ preserves detection of (1). The kernel on enlargement is a quotient of the sum of $H^0(k_w,\bar T_n(-1))=H^0(k_w,W_n)$ over these places of $K$. These groups vanish since $\#E(\mathbf F_7)=12$ and $\#E(\mathbf F_{13})=21$, prime to the study primes here. This descent does not require injectivity on the Picard contribution over $M_n$. [Kato, §§1–2, especially the definition in §2.2](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=11).

## The degree-one pairing and the fixed old level

Fix one of the connected components $Y$ in (3) over the enlarged $S$-integer base $B$ of $M_n$. Write $J^\circ$ for the generalized Jacobian of the compactification with reduced modulus all its cusps. For $z\in H^2(Y,\mu_m^{\otimes2})$ use the Leray edge class $k(z)\in H^1(B,R^1f_*\mu_m^{\otimes2})$, where $f:Y\to B$. The open affine geometric curve has no $H^2$. The proper smooth compactification and the finite étale cusp divisor give base change and lissity over $B$, by localization and the surjectivity of the geometric degree map from the cusp divisor. For each pair of sections in (3), the difference of evaluations $P^*z-Q^*z$ is the cup of $k(z)$ with $\operatorname{Kum}_m([P]-[Q])\in H^1(B,J^\circ[m])$ using the homology–cohomology contraction, with sign fixed by ordering the endpoints.

To see this integrally, the relative geometric $H^1$ of $(Y,\{P,Q\})$ is an extension of $H^1(\bar Y,\mu_m^{\otimes2})$ by the quotient of two degree-zero coefficient lines by their diagonal. Identify this latter quotient with $\mu_m^{\otimes2}$ by first value minus second. The dual relative homology is an extension of $\mathbf Z/m$ by geometric abelian homology. Its torsor of lifts of $1$ is the abelian étale path torsor from $Q$ to $P$ modulo $m$. The generalized Abel map based at $Q$ identifies this with the torsor of $m$th roots of $[P]-[Q]$ in $J^\circ$: it gives the homology of the open curve including its cusp loops. The order-$m$ path construction is compatible with good reduction on $B$. The connecting homomorphism of geometric cohomology on $H^1(B,-)$ is cupping with this extension; comparison with the restriction maps to the two sections gives the claimed difference formula. The sections are disjoint on this good model since their first markers are distinct prime-to-residue-characteristic torsion points. This produces in (3) actual degree-one Kato edge classes and actual CM divisor Kummer classes at every level.

Forgetting the first marker sends every paired divisor difference to zero even before summation. In fact let $d_t\bmod N$ equal $0\bmod90$ and $-t\bmod m$. Then $P_1\mapsto P_1+[d_t]D_A$ sends $[t]R_n$ to $-[t]\bar R_n$ while fixing $D_A$. Thus the divisors retain a genuine unipotent transformation at level $p^n$.

Alternatively quotient by the order-$p^j$ subgroup of the first marker for any $0\le j\le n$ and retain the prime-to-$p$ marker (using the same unit convention to extract $A$ on both sides). The two images are $(E,[\pi^j]A)$ and $(E,[\bar\pi^j]A)$ after identifying the quotients via the two CM isogenies. Take $\pi=\psi(\mathfrak p)$; both multipliers at the old level are then arithmetic Frobenius elements of its Galois group. They permute $\mathcal A_n$. Hence for every $t$ the two old divisor sums agree for each $j$. A change of generators by global CM units gives isomorphic marked curves. These computations concern the stated forgetful and degeneracy maps. Projecting along a mixed cyclic subgroup or using a different local vector requires a further comparison. The marked cup in (1) has acquired a genuine modular Kato realization. Its value on the surviving CM divisors and an upper bound on the original strict Selmer group are still open.
