# R1579 — Both ordinary localizations of the fixed elliptic K2 class at 31

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-both-ordinary-localizations-of-the-fixed-elliptic-k2-class-and-its-brauer-pairing-at-thirty-one.md)。以下保留全部证明正文。

# Both ordinary localizations of the fixed elliptic $K_2$ class and its Brauer pairing at 31

Set $K=\mathbf Q(\sqrt{-3})$, $\omega=(-1+\sqrt{-3})/2$, $E:y^2=x^3+225$, $p=31$, $T=T_{\mathfrak p}E$, $W=T^{-1}$ and $S=\{v:v\mid30p\}$. Use the actual orbit $\mathcal A$ of 648 primitive $90$-torsion marks and the fixed rational motivic class $\Xi$ of [the opposite regulator formula](../notes/2026-12-10-a-fixed-motivic-class-for-the-opposite-selmer-ideal-and-two-nonzero-local-regulators.md). Write $z_K$ for its degree-one integral smoothed étale moment in $H^1(G_{K,S},T(1))$, with smoothing integer $s=91$. The earlier local calculation gives a generator at $\mathfrak p$. Here we prove that the same $z_K$ also generates $H^1(K_{\bar{\mathfrak p}},T(1))$. Consequently the actual normalized class $\eta_K\in H^1(G_{K,S},W)$ and $z_K$ pair to an integral generator of the line of anti-invariant Brauer rows supported at the two primes above $31$. This second calculation also gives a splitting over the auxiliary towers with arbitrarily many inert conductors.

## Collapsing the connected CM kernel

Work at $\bar{\mathfrak p}$. Write $\varpi$ for the CM endomorphism whose reduction there is arithmetic Frobenius on points, and $\lambda=\bar\varpi$. Their product is $p$. The residual representation $T/p$ at this place is the étale line $E[\lambda]$. Its Frobenius eigenvalue is $a_p$ modulo $p$. Kings's Theorem 4.2.9 expresses the first moment as the Kummer sum of $\theta_s(-Q)$ weighted with the $p$-primary component of $Q$ over $[p]Q=A$, $A\in\mathcal A$. The integral version and the comparison with $\Xi$ are as in [the integral moment over the auxiliary fields](../notes/2026-12-10-a-distribution-of-elliptic-cup-products-with-the-original-marked-prime-unit-as-its-total-trace.md). In degree one the divided-power factorial is $1$. The level normalizations are $p$-units, and $s^2-s^{-1}$ is a unit at $31$. Kings's Theorem 4.2.2(ii) gives the exact norm $[\varpi]_*\theta_s=\theta_s$. [Kings, §§4.2.1 and 4.2.5](https://arxiv.org/pdf/math/0003113).

Project first to $E[\lambda]$. For fixed $D=[\varpi]Q$ the projected $p$-component is constant on the entire $E[\varpi]$-fiber, since $E[p]=E[\varpi]\oplus E[\lambda]$. It equals $\varpi^{-1}$ times the $p$-component of $D$. Summing the Kummer classes in that fiber uses the norm above. This step is valid before any extension splitting the connected kernel: over a field containing the required étale $D$ the transfer of a Kummer class of a finite étale algebra is the Kummer class of its norm. In characteristic zero the algebra of $[\varpi]$-division points is finite étale even at this place. The two minus signs from the argument and choice of the $p$-component can also be retained explicitly; the change of sign on $\theta_s$ has constant ratio by its even divisor and does not affect the weighted product below.

Let $R$ be a generator of $E[\lambda]$. In $E[90]$ the endomorphism $[\lambda]$ is invertible. The remaining $D$ are $B_A+[i]R$, where $B_A=[\lambda]^{-1}A$ **in $E[90]$** and $0\le i<p$. All are unramified at the chosen place. Thus, up to one nonzero scalar and the basis $R$, the local class modulo $p$ after unramified restriction is
$$
              \sum_{A\in\mathcal A}\sum_{i=1}^{p-1}
                     i\,\operatorname{Kum}\big(f(B_A+[i]R)\big),
              \qquad f=\psi_{91}.                                    \tag{1}
$$
Here $\psi_{91}$ is the ordinary division polynomial. Its divisor is $E[91]-91^2[O]$, so $f$ differs from $\theta_s^{-1}$ by a constant. In (1) this constant is raised to an exponent divisible by $p$. All evaluations are units because the reduction of the old mark has exact order $90$ and the other component is étale of order $p$.

The six unit multiples of the selected old Galois orbit partition all primitive $90$-marks, as checked by the three Frobenius generators at $7,13,19$ in the linked original computation. Hence for detecting vanishing one may use any primitive common generator $B$ and take its orbit under those three Frobenius pairs. Changing $B$ changes this orbit by an element $u\in\mu_6$. Under $z\mapsto uz$ the ratio $f(uz)/f(z)$ is constant, by its divisor. Reindexing the kernel $R$ therefore multiplies (1) by a nonzero scalar. This proves invariance of the unit test without choosing an unmarked divisor.

## Evaluating in an unramified ring modulo $p^2$

Let $D_f$ be an unramified extension of $\mathbf Q_p$ of degree $f_0$ containing $B$ and $R$, let $k$ be its residue field, and let $\sigma$ be the unramified Frobenius lift. On the actual marked torsion, $\sigma P=[\varpi]P$: both actions preserve these finite étale groups, and agree after reduction. For a lift of the residue point $P$ define
$$
          d(P)=\frac{f(P)^p/f([\varpi]P)-1}{p}\pmod p .               \tag{2}
$$
On the open set in question $f^p/[\varpi]^*f$ is identically $1$ after reduction as a rational function on the curve. Indeed $[\varpi]$ reduces to relative Frobenius in the fixed $\mathbf F_p$-model and $f$ has rational integral coefficients. Consequently (2) is a regular function of the residue point alone. One can lift its coordinates by a single Hensel correction to $y$ and work modulo $p^2$. At the original unramified torsion lift, writing $f(P)=[b](1+pt)$ as Teichmüller unit times principal unit gives $d(P)=-\bar t^p$. A unit of $D_f$ is a $p$th power precisely when $\bar t=0$. Additivity of these digits for products proves that (1) is nonzero precisely when
$$
                   \mathcal D=\sum_{A,i} i\,d(B_A+[i]R)\ne0.         \tag{3}
$$
Restriction preserves this test because $f_0$ is prime to $p$ here. Multiplication by $a_p$ permutes the coefficients of the Frobenius orbits, yielding the additional check $a_p\mathcal D^p=\mathcal D$.

The script constructs $k$ from the order of $\varpi$ modulo the ideal $(90\lambda)$. It checks both the tangent and the point action of Frobenius, all three primitivity conditions at the prime ideals over $2,3,5$, and the exact order of $R$. It works in $(\mathbf Z/p^2)[X]/(\widetilde m)$, where $\widetilde m$ is the monic lift of the defining polynomial of $k$. Each inverse uses one Newton step from the inverse modulo $p$. It evaluates $\psi_{91}$ by the odd and even division polynomial recursions and enumerates every Frobenius orbit of the pairs $(A,i)$. Three distinct orbits are independently evaluated using a second lift of their $x$-coordinate.

At $31$ the result is $\varpi=1+6\omega$, $a_{31}=-4$, $f_0=30$. The $648\cdot30$ pairs form 648 Frobenius orbits. In the FLINT power basis of the recorded calculation the value of (3) is $6X^9$, which is nonzero. The power-basis value specifies the reproducible run; its nonvanishing is independent of that basis. The script commit is $\mathtt{0bf609c06bfd424de7d1721bc4c6773185d2a5d3}$ and the request head is $\mathtt{b13fd5569714110d94714fdb4358784dac2fbcd1}$. The output SHA-256 is $\mathtt{765c9e9a50fc8ee7141232f1fc2d849205cdd2fc8dc463f358e0b168cad3f65d}$. [Exact script](../scripts/verify_etale_k2_localization.py). [Actions run 48490866652, job 148961137095](https://github.com/Rogerhu12/math-research-public/actions/runs/48490866652/job/148961137095).

Here $H^1(K_{\bar{\mathfrak p}},T(1))$ is free of rank one, its reduction is the residual local group, and local duality identifies its dual with $H^1(K_{\bar{\mathfrak p}},W)$. These facts follow from the nonanomalous residual $H^0$ gates for the module and its Cartier dual in the opposite regulator formula. Thus (3) gives an integral generator at the second prime. At $\mathfrak p$ the separate degree $p-4$ differential test in that formula already gives a generator for this same global class.

## The two ordinary conditions over all inert auxiliary layers

Use the fields, the marked pair $w,cw$, and the local dual bases of the distribution theorem linked above. Thus $L=K\prod_r D_{r,b_r}$ for finitely many inert rational auxiliary conductors $r\equiv-1\bmod90$, $r\equiv1\bmod p^{b_r}$, with $p$ a $p^{b_r}$th power modulo $r$. Put $H=\operatorname{Gal}(L/K)$ and $\mathcal R=\mathbf Z_p[H]$. Write $P,Q\in\mathcal R$ for the two localization rows of its actual conductor-raised elliptic class $z_L$. Both augmentations are the corresponding base localizations multiplied by $\prod_{r\mid m}(1+r^{-1})$, a unit. Since $H$ is a $p$-group, both $P$ and $Q$ are units in $\mathcal R$. The global $H^1(T(1))$ at these layers is free of rank one over $\mathcal R$, generated by $z_L$, and either localization is now an integral isomorphism. For the vanishing at the complementary local condition one may use the same Selmer-complex filtration as in the distribution theorem: the complex with one zero condition and one relaxed condition is acyclic on the residue line since the corresponding localization is an isomorphism and the unrestricted degree-two group is zero. Devissage gives the integral and all finite coefficient statements. Duality gives the conclusions for $W$ with the two local conditions interchanged.

There is also a direct integral Brauer pairing over **every** such $L$. Let $U=QP^{-1}$, $z^\circ=P^{-1}z_L$, and let $\eta_K$ be the global class with second base coordinate equal to $1$. Under the local dual bases its first coordinate is $-\operatorname{aug}(U)$ by global reciprocity. Let $\eta=\operatorname{res}_{L/K}\eta_K$. The first row of $z^\circ$ is $\delta_1$ and the second is $U$. The local invariants of $z^\circ\cup\eta$ over $w$ are $-\operatorname{aug}(U)\delta_1$ and those over $cw$ are $U$. The identification of target local invariant lines commutes with conjugation, which exchanges $hw$ and $hcw$. Thus the map
$$
 H^1(G_{L,S_L},T(1))\longrightarrow \mathcal R,\qquad
 z\longmapsto
   \big(\operatorname{inv}_{hw} e^-(z\cup\eta)\big)_{h\in H},
 \qquad e^-=(1-c)/2,                                                   \tag{4}
$$
takes $z^\circ$ to $-(\operatorname{aug}(U)\delta_1+U)/2$. Its augmentation is $-\operatorname{aug}(U)$, a unit. Because $H$ commutes with $c$ and $\eta$ is restricted from the base, (4) is $\mathcal R$-linear. It is an isomorphism and remains so modulo every $p^a$. The local class is zero away from the primes over $p$: the old cohomology gates persist and the added inert primes have residual Frobenius eigenvalue $-1$ on the paired modules. The lift $z\mapsto e^-(z\cup\eta)$ splits the localization of integral degree-two Kummer cohomology onto the full anti-invariant $p$-supported Brauer rows. The proof does not require triviality of the class group of $L$.

## The marked prime unit in the same Brauer line

At $K$, choose the local reciprocity sign so the invariant of the Kummer class of a uniformizer cupped with an unramified additive character of arithmetic Frobenius value $1$ is $1$. For each $a\ge1$ put $N=p^a$. There is an inert rational prime $s_a$ with $s_a\equiv1\bmod N$ for which $p$ has primitive image in $\mathbf F_{s_a}^{\times}/(\mathbf F_{s_a}^{\times})^N$. To see this, first split $\mathbf Q(\mu_N)$ and prescribe a generator of the Kummer extension obtained by adjoining an $N$th root of $p$. The degree over $\mathbf Q(\mu_N)$ is $N$: $p$ is not a $p$th power in that abelian field, since adjoining any one $p$th root would also give the degree-$p$ nonnormal pure field after multiplying by a root of unity. The splitting field is ramified only at $p$ and is disjoint from the quadratic field $K$ ramified at $3$. Chebotarev supplies the required prime. The same choice can split any prescribed finite product of the real auxiliary cyclotomic layers by disjoint prime conductors. Let $\nu_a$ be the order-$N$ additive character through $\mathbf Q(\mu_{s_a})$, normalized to $\nu_a(\operatorname{Fr}_p)=1$.

On $K$, for $v_0=\pi/\bar\pi$, the class $[v_0]\cup\nu_a$ has local invariants $(1,-1)$ at the two places over $p$. At the new inert prime its invariant is zero by the local projection formula, since $v_0$ has norm $1$ to $\mathbf Q_{s_a}$. At all other finite places both factors have zero residue pairing. The Kummer-to-Brauer map at finite coefficients is injective for $K$ with this enlarged set, since its class number is one. Global reciprocity therefore identifies the finite coefficient reductions **as global classes**:
$$
          z_K\cup\eta_K =
              -Q_K\, [v_0]\cup\nu_a
       \quad\text{in }H^2(G_{K,S\cup\{s_a\}},\mu_N),                 \tag{5}
$$
where $Q_K$ is the second localization of $z_K$ in the fixed local dual basis. This coefficient is a unit. In particular (5) has order $p^a$ at every depth. Distinct primes $s_a$ may be used for different $a$.

The pairing just evaluated uses $z_K$ in $T(1)$, $\eta_K$ in $T^{-1}$, and product coefficient $\mathbf Z_p(1)$. The original marked-unit cup $[v_0]\cup\eta_K$ has coefficient $T^{-1}(1)$. Formula (5) identifies two nonzero classes with the *same* coefficient and records exactly where the marked input occurs. Converting it to an upper bound for the usual $\Sha(E/\mathbf Q)[p^\infty]$ still requires an argument controlling that last elliptic coefficient.


## 补证：The original elliptic cup from two marked CM specializations of Kato's zeta element

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-original-marked-elliptic-cup-as-a-difference-of-two-cm-specializations-of-katos-siegel-unit-class.md)。以下保留全部证明正文。

# The marked elliptic cup as a difference of two CM specializations of Kato's Siegel-unit class

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, $\mathfrak f=(90)$ and $p>7$ be an ordinary split nonanomalous study prime. Put $T=T_{\mathfrak p}E$, $W=T^{-1}$, $\bar T=W(1)$ and $S=\{v:v\mid30p\}$ with the Tate convention at infinity. Write $\psi$ for the character of $T$, $\alpha=\psi\bmod p$, $\omega_p$ for the residual cyclotomic character and $v_0=\pi/\bar\pi$, where $(\pi)=\mathfrak p$. Fix $s=91$ and assume $p\nmid s(s^2-1)(s^3-1)(s^5-1)$. Assume that the opposite regulator at $\mathfrak p$ is a unit, as proved for $p=31,67$ in [the fixed regulator computation](../notes/2026-12-10-a-fixed-motivic-class-for-the-opposite-selmer-ideal-and-two-nonzero-local-regulators.md). Let $\eta_K\in H^1(G_{K,S},W)$ be normalized by a local generator at $\bar{\mathfrak p}$. This global lattice is free of rank one and reduces onto the full $H^1$ at every $p^a$.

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

The finite Gras theorem for elliptic units now says that projected elliptic units generate this entire lattice. A single generator is $e_\chi u_1$. The conductor of $\chi$ is exactly $\mathfrak f p$: its old inertia image is faithfully preserved under reduction, and both tame factors at $p$ are nontrivial. A modulus missing any conductor exponent has zero $\chi$-contribution. From higher moduli the distribution sends Robert values to conjugates of the primitive-conductor value acted on by integral Euler factors. Different primitive marks are conjugate modulo global units. Changing smoothing ideals gives integral multiples of the primitive generator since the factor for $s$ is $s^2-s^3$ (in the inverse Frobenius convention $s^2-s^{-3}$), a unit under the stated exclusions. This uses the argument of [the inverse-character unit calculation](../notes/2026-12-10-the-inverse-character-robert-unit-and-the-opposite-selmer-obstruction.md) on the character $\omega_p\alpha$ of the full split Tate field. The argument uses the conductor on each inertia group and does not require $\chi$ to be faithful on all of $\Delta$. [Rubin, Theorem 3.3](https://doi.org/10.1007/BF01239508). [Oukhaba–Viguié, §4](https://arxiv.org/pdf/1102.0903).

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


## 补证：The primitive torus coordinate and exact local central sign of the actual CM divisors

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-primitive-torus-coordinate-of-the-marked-cm-divisors-and-their-exact-central-sign.md)。以下保留全部证明正文。

# A primitive torus coordinate of the marked CM divisors and their exact central sign

We use the notation and hypotheses of [the two CM specializations of Kato's zeta element](../notes/2026-12-10-the-original-marked-elliptic-cup-as-a-difference-of-two-cm-specializations-of-katos-siegel-unit-class.md). In particular $p>7$ is split and nonanomalous for $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $T=T_{\mathfrak p}E$, $W=T^{-1}$, $v_0=\pi/\bar\pi$, $m=p^n$, $N=90m$ and $s=91$. Use $L_n=K(E[p^n])$, $M_n=L_nK(E[90])$ and the full original old orbit $\mathcal A_n$. The two universal Siegel units on $Y(m,N)$ are $f_1,f_2$ with smoothing $s$; Kato's integral element is $\{f_1,f_2\}$. Our two sections are
$$
                 P^\pm_{A,t}=(E,T^\pm_t,D_A),\qquad
   T^+_t=tR_n,\quad T^-_t=-t\bar R_n,\quad D_A=A+R_n+\bar R_n .
$$
For every $A$ and every $t\in(\mathbf Z/m)^\times$ the sections lie on the same component. The sum over $t$ of their differences has an explicit generalized-Jacobian coordinate of exact Kummer order $p^n$ over $M_n$. Moreover the full corestriction giving the original $W(1)$ cup uses only the odd part of the $p$-central involution. These conclusions concern the marked divisors and the integral correspondence; the nonvanishing of their elliptic degree-two cup remains a separate question.

## A modular unit on the generalized Jacobian

Write $Y_t$ for the component labelled by the Weil pairing of $P^\pm_{A,t}$. This label varies with $t$ and is independent of $A$. Let $J_t^\circ$ be the generalized Jacobian with reduced modulus its full cusp divisor. A modular unit $f$ defines a homomorphism $f_*:J_t^\circ\to\mathbf G_m$ taking a degree-zero divisor disjoint from the cusps to the product of its $f$-values with their multiplicities. Indeed, for a function congruent to one at all the cusps, its divisor has product one by Weil reciprocity, since $f$ has no zeros or poles elsewhere. This is also the universal property of the generalized Abel map; multiplying $f$ by a constant leaves $f_*$ unchanged.

Fix one $A$ temporarily and on each $J_t^\circ$ take $d_{A,t}=[P^+_{A,t}]-[P^-_{A,t}]$. The two values under these homomorphisms are
$$
 f_{1*}(d_{A,t})=\theta_s(tR_n)/\theta_s(-t\bar R_n),\qquad
 f_{2*}(d_{A,t})=1.                                                   \tag{1}
$$
In the product of these generalized Jacobians over the different components, use the homomorphism given by the product of the $f_{1*}$. By the two exact partial norms in the preceding source,
$$
                        \prod_t f_{1*}(d_{A,t})=v_0^{\,s^2-1}.         \tag{2}
$$
The fraction $v_0$ has valuation one at $\mathfrak p$ in $K$, hence is not a $p$th power there. It is not a $p$th power in $M_n$ either. This is an abelian extension of $K$ containing $\mu_{p^n}$. If it contained one $p$th root it would contain all of them, and the subfield generated by any one would have degree $p$ by the valuation. Such an extension of $K$ cannot be normal: normality would also put $\mu_p$ in that degree-$p$ field, whereas $[K(\mu_p):K]=p-1$. All subextensions of $M_n/K$ are normal. Since $\mu_{p^n}\subset M_n$, any class of order dividing $p^{n-1}$ in $M_n^\times/M_n^{\times p^n}$ is represented by a $p$th power: if $x^{p^{n-1}}=y^{p^n}$ then $x/y^p\in\mu_{p^{n-1}}\subset M_n^{\times p}$. Consequently the Kummer class of (2) has exact order $p^n$, as $s^2-1$ is a $p$-unit. The $m$-Kummer class of the tuple $(d_{A,t})_t$ has exactly that order by functoriality. This argument uses the arithmetic of the true marked prime unit even at deep levels where its valuations in $M_n$ are divisible by $p$.

The effect on the actual evaluation can be given without a choice of a complementary cuspidal subspace of cohomology. On the $S$-integer base enlarged at $7,13$ put $c_A=\theta_s(D_A)$, an invertible base function. Then
$$
             \{f_1,f_2\}=\{f_1,c_A\}+\{f_1,f_2/c_A\}.
$$
The second symbol pulls back to zero at **both** $P^+_{A,t}$ and $P^-_{A,t}$: its second entry is $1$. The first symbol gives the exact difference $\{f_{1*}(d_{A,t}),c_A\}$. Its relative degree-one realization is the base Kummer class of $c_A$ contracted with the pullback of the Kummer coordinate on $\mathbf G_m$ through $f_{1*}$, with the common cup-order sign. Pure base degree-two classes have equal pullbacks to the two sections and disappear from this formula. Thus the complete unprojected pairing is accounted for by the genuine torus coordinate (1) and the given base elliptic units. A proper-Jacobian projection can alter both terms of this decomposition and is an additional assertion.

## The exact $p$-center of the integral comparison

Let $j$ be the central level automorphism with $p$-component $-I$ and old component $I$. At the two-section curve it sends $(P_1,P_2)$ to $(-P_1,[d]P_2)$ with $d=-1\bmod m$ and $d=1\bmod90$. It preserves each component and is defined over the base. Since $p$ is odd the two projectors $e_\pm=(1\pm j^*)/2$ are integral at $p$.

There is an element $\sigma\in\operatorname{Gal}(M_n/K)$ acting on $E[p^n]$ by $(-1,-1)$ and fixing $E[90]$. Existence uses the two independent inertia factors and their disjointness from the old field. This element fixes $\mu_m$ by the Weil pairing. It carries each section $P$ in the comparison to $jP$. Its action on the basis $w_n$ of $W(-1)/m$ is $-1$. For any global étale class $z$ of the modular curve defined over the original field, functoriality therefore gives
$$
     \sigma\big(P^*e_+z\otimes w_n\big)
                       =-(jP)^*e_+z\otimes w_n
                       =-P^*e_+z\otimes w_n .
$$
After corestriction to $K$ this class is zero. This argument applies integrally at every $n$ to the two CM sections individually and then to their sum. In particular the full $W(1)$ cup of the preceding source is calculated by $e_-\{f_1,f_2\}$ on these sections. The same $p$-central sign holds for the other coefficient basis $T(-1)$.

This also describes what a fixed-level degeneracy can see even when it retains a mixed cyclic subgroup. For integers $a,b$ and any $j'\le n$, a cyclic subgroup specified by the two $p$-components as a span of a linear combination at level $p^{j'}$ is unchanged when **both** components are negated. The old marker is unchanged. Any degeneracy map obtained by quotienting by such a cyclic subgroup and retaining the old level thus factors through the $+$-part for this central action. Its old pullback contributes zero after the weighted corestriction above. At the level of classical representations, every unramified representation at $p$ has $-I$ acting by $+1$ on its entire local space if its central character is unramified. A twist through determinant leaves this sign unchanged since $\det(-I)=1$. This includes the original fixed weight-two newform of $E_{225}$ with any determinant twist. The calculation identifies precisely which local center is present, together with a primitive torus evaluation on the actual CM divisors.


## 补证：An odd critical CM comparison on induced lattices and its precise Eisenstein congruence length

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-odd-critical-cm-carrier-of-the-marked-elliptic-cup-and-its-integral-eisenstein-specialization.md)。以下保留全部证明正文。

# The odd critical CM carrier of the marked elliptic cup and its integral Eisenstein specialization

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and let $p>7$ split in $K$. Choose $\mathfrak p=(\pi)$ and $\pi\bar\pi=p$. Use arithmetic Frobenius and the embedding at $\mathfrak p$. Write $\psi_p,\bar\psi_p$ for the characters on the two integral CM Tate lines of $E$. Their product is $\chi_{\rm cyc}$. The marked elliptic cup has coefficient $\bar T=\mathbf Z_p(\bar\psi_p)$, input $v_0=\pi/\bar\pi$, and odd central sign at $p$. We exhibit a weight-two CM system at the levels $Y(p^a,90p^a)$ with this sign and coefficient. The realization uses a character twist on $G_K$. We compute its critical slope, its integral Eisenstein specialization, and its tangent on the two actual prime units. See [the marked elliptic cup](../notes/2026-12-10-the-original-marked-elliptic-cup-as-a-difference-of-two-cm-specializations-of-katos-siegel-unit-class.md) and [the torus coordinate and the central sign](../notes/2026-12-10-a-primitive-torus-coordinate-of-the-marked-cm-divisors-and-their-exact-central-sign.md).

## Removing the old conductor

Let $\omega$ be the Teichmüller character of $\mathbf Z_p^\times$ and put $\langle u\rangle=u/\omega(u)$. Set $\widetilde\alpha=\omega\circ\psi_p$. For ideals away from the conductors the algebraic Hecke character $\psi$ of $E$ has $\psi((x))=\epsilon(x)x$, where $\epsilon(x)\in\mu_6$. Its conjugate has value $\epsilon(x)^{-1}\bar x$. All sixth roots of unity are Teichmüller units at $\mathfrak p$. Hence the algebraic Hecke character corresponding to $\bar\psi_p\widetilde\alpha$ extends across the entire old conductor:
$$
                 \nu((x))=\bar x\,\omega(x),\qquad ((x),\mathfrak p)=1.
                                                                    \tag{1}
$$
The value is independent of the generator because $\bar u\,\omega(u)=1$ for $u\in\mu_6$. Since $K$ has class number one, (1) defines it on every ideal prime to $\mathfrak p$. Its infinity type in this convention is $(0,1)$ and its exact finite conductor is $\mathfrak p$, as seen from the nontrivial residual character at that prime.

The classical theta series of $\nu$ is a normalized cuspidal eigenform of weight two, level $3p$ and nebentype $\chi_K\omega$. Indeed $\nu((r))=r\omega(r)$ on rational $r$ and the conjugate infinity types differ. One can equally form the holomorphic series of $\nu^c$ and conjugate the index ideals. The sole $p$-Euler root is $\nu(\bar{\mathfrak p})=\pi\omega(\bar\pi)$, of valuation one. The local central $-1$ at $p$ acts by $-1$. The old conductor divides $90$. Twisting the marked CM summand of the induced representation over $K$ by $\widetilde\alpha^{-1}$ gives $\bar T\otimes\mathbf Q_p$. On the subgroup fixing the Weil component of the two original marked CM sections, the finite coefficient weight $\psi_p^{-1}\chi_{\rm cyc}^{-1}\bmod p$ equals $\widetilde\alpha^{-1}\bmod p$. Thus the character on the divisor permitted by this component agrees with the one used on the marked line.

## The integral system

For $a\ge1$ take $\Gamma_a=(1+p\mathbf Z_p)/(1+p^a\mathbf Z_p)$ and $R_a=\mathbf Z_p[\Gamma_a]$. Denote the class of a principal unit by $[u]_a$. In the following sums every nonzero integral ideal $(x)$ prime to $\mathfrak p$ occurs once:
$$
 \begin{split}
       f_a(q)&=\sum_{(x)}\bar x\,\omega(x)[\langle x\rangle]_a q^{Nx},\\
       h_a(q)&=\sum_{(x)}\langle x\rangle^{-1}[\langle x\rangle]_a q^{Nx}.
 \end{split}                                                       \tag{2}
$$
The sums are independent of the generators, integral, and compatible under $R_{a+1}\to R_a$. With $\vartheta=q\,d/dq$ they satisfy
$$
                   \vartheta h_a=f_a,\qquad
 U_p h_a=\langle\bar\pi\rangle^{-1}[\langle\bar\pi\rangle]_a h_a,\qquad
 U_p f_a=\pi\omega(\bar\pi)[\langle\bar\pi\rangle]_a f_a.             \tag{3}
$$
Multiplication by $\bar{\mathfrak p}$ bijects the ideals of norm $n$ occurring in (2) with those of norm $pn$, and $Nx/\langle x\rangle=\bar x\omega(x)$. At a finite-order character $[u]_a\mapsto\xi(u)$ the first series is the classical cusp form for $\nu((x))\xi(\langle x\rangle)$. Its level is $3p^j$, where $j=1$ for $\xi=1$ and $p^j$ is the exact conductor of $\xi$ otherwise. All are available at $Y(p^a,90p^a)$ and retain the odd local center. The second sum has a weight-zero ordinary interpolation: replace $\langle x\rangle^{-1}$ by $\langle x\rangle^k$, $k\in\mathbf Z_p$. At positive integers $k\equiv0\bmod(p-1)$ these specialized sums are classical ordinary CM theta series of weight $k+1$ with the $\mathfrak p$ factor omitted. For $\xi=1$ this is the ordinary stabilization of the unramified form. Such $k$ approach $-1$ $p$-adically. The factors $\langle x\rangle^k$ approach $\langle x\rangle^{-1}$ uniformly in the integral $p$-units $x$ and the nonarchimedean triangle inequality preserves the bound for every coefficient sum. This proves the asserted interpolation without projecting $f_a$ to slope zero. See [the classical CM family constructions](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.816.pdf).

The evaluation
$$
     {\rm sp}_a:R_a\longrightarrow\mathbf Z/p^a,\qquad [u]_a\mapsto u\bmod p^a
$$
is a ring homomorphism at every depth. Let $e_K$ be the weight-one theta series of the trivial ideal character normalized by the count of integral ideals of each positive norm. Put $V_p e(q)=e(q^p)$. The constant cancels in $e_K^{\rm ord}=(1-V_p)e_K$. Ideal by ideal,
$$
                {\rm sp}_a(h_a)=e_K^{\rm ord},\qquad
                {\rm sp}_a(f_a)=\vartheta e_K^{\rm ord}\pmod {p^a}.     \tag{4}
$$
At $n=p^t m$, $p\nmid m$, the coefficients on the right are $\sum_{d\mid m}\chi_K(d)$ and $p^t m\sum_{d\mid m}\chi_K(d)$. Thus (4) retains all higher-depth terms at indices divisible by $p$. In the inverse limit $\Lambda=\mathbf Z_p[[1+p\mathbf Z_p]]$, the specialization $[u]\mapsto u$ gives exact equality of integral $p$-adic $q$-series.

Put $\mathcal X(g)=\widetilde\alpha(g)[\langle\psi_p(g)\rangle]$. The induced CM lattice is
$$
             \mathcal V={\rm Ind}_{G_K}^{G_{\mathbf Q}}
                    \Lambda(\bar\psi_p\mathcal X).
$$
Every finite-character specialization gives the corresponding induced CM representation. Over $G_K$ the identity coset is an integral direct summand. Twisting this summand by $\mathcal X^{-1}$ gives $\Lambda\otimes\bar T$ identically. Under $\operatorname{sp}$ the untwisted lattice splits integrally as
$$
         \mathbf Z_p(1)\oplus\mathbf Z_p(\chi_K)(1),                    \tag{5}
$$
since $\bar\psi_p{\rm sp}(\mathcal X)=\chi_{\rm cyc}$ and $2$ is a unit. At finite depth $\operatorname{sp}_a(\mathcal X)=\psi_p\bmod p^a$. Twisting the marked coset back by this character recovers $\bar T/p^a$. This calculation takes place on the induced lattice and uses no integral Hecke projector on a modular Jacobian.

## The tangent on two prime units

Put $\ell(g)=\log_p\psi_p(g)/\log_p(1+p)$ and $\bar\ell(g)=\log_p\bar\psi_p(g)/\log_p(1+p)$. The lift of $\operatorname{sp}$ defined by $[u]\mapsto u(1+\varepsilon\log_p(u)/\log_p(1+p))$, $\varepsilon^2=0$, is integral. On $G_K$ the tangent of $\mathcal V$ after removing $\chi_{\rm cyc}$ is diagonal with entries $\ell,\bar\ell$ in the CM coset basis. In the sum and difference basis of (5) it is
$$
     \begin{pmatrix}
       (\ell+\bar\ell)/2&(\ell-\bar\ell)/2\\
       (\ell-\bar\ell)/2&(\ell+\bar\ell)/2
     \end{pmatrix}.                                                    \tag{6}
$$
The off-diagonal character is anticyclotomic. Put $L=\log_p(\bar\pi)/\log_p(1+p)\in\mathbf Z_p$. For local reciprocity taking a uniformizer to arithmetic Frobenius in an unramified extension one has
$$
 \begin{array}{c|rr}
        &\ell\circ{\rm rec}_{\mathfrak p}&
                        \bar\ell\circ{\rm rec}_{\mathfrak p}\\ \hline
   p    &-L& L\\
   v_0=\pi/\bar\pi & L&L .
 \end{array}                                                          \tag{7}
$$
Indeed $\ell$ is unramified at $\bar{\mathfrak p}$ with Frobenius value $L$. The logarithm kills all old finite inertia. Global reciprocity on $\pi$ gives $\ell({\rm rec}_{\mathfrak p}\pi)=0$ and on $\bar\pi$ gives $\ell({\rm rec}_{\mathfrak p}\bar\pi)=-L$. The character $\bar\ell$ is unramified at $\mathfrak p$ with Frobenius value $L$, yielding $L,0$ on $\pi,\bar\pi$ there. Generator unit factors have zero logarithm. A unit in $\mathbf Q_p$ with zero logarithm is a root of unity, while $|\bar\pi|_{\mathbf C}=\sqrt p$. The determinant is therefore $-2L^2\ne0$ at every such split prime. The index of the rows in these two integral coordinates is $p^{2v_p(L)}$.

After the twist by $\mathcal X^{-1}$ on $G_K$ the marked coset is constant $\bar T$ with zero tangent. The conjugate coset at $\operatorname{sp}$ is also $\bar T$, with tangent $\bar\ell-\ell$. Its evaluation on $v_0$ in (7) vanishes. Thus the two-unit determinant concerns the untwisted system and specifies exactly which entry survives on the elliptic coefficients. A Selmer bound would require a class on the marked coset with the required local conditions. Equations (4) and (7) alone do not supply one.

## The integral congruence length at every finite-order specialization

Use $1+U=[1+p]/(1+p)$ as coordinate on $\Lambda$, so that $\operatorname{sp}(U)=0$. As characters on $G_K$ there is an exact equality
$$
       \bar\psi_p\mathcal X=\chi_{\rm cyc}(1+U)^\ell .
$$
The half sum $m=(\ell+\bar\ell)/2$ extends to $G_{\mathbf Q}$ as $\log_p\chi_{\rm cyc}/(2\log_p(1+p))$. Normalize $\mathcal V$ by the inverse scalar $\chi_{\rm cyc}(1+U)^m$. On $G_K$ the normalized characters are $z=(1+U)^d$ and $z^{-1}$, where $d=(\ell-\bar\ell)/2$. Complex conjugation interchanges the cosets. On the sum and difference lines it is $\operatorname{diag}(1,-1)$. A $G_K$ element acts in that basis by
$$
        \frac12\begin{pmatrix}z+z^{-1}&z-z^{-1}\\
                               z-z^{-1}&z+z^{-1}\end{pmatrix}.         \tag{8}
$$
On any split Frobenius the trace difference from the normalized Eisenstein representation $\mathbf 1\oplus\chi_K$ is $(z-1)^2/z$. Inert Frobenius has trace zero in both representations.

There is a split good prime with $d$ a unit. Inertia at $\mathfrak p$ acts surjectively on principal units on the $\psi_p$ line by Lubin–Tate theory, and trivially on the conjugate line. Choose an element with $\ell=1\bmod p$, $\bar\ell=0\bmod p$, and use Chebotarev in the finite Galois extension cut out by both reductions of the logarithms modulo $p$ and the quadratic character of $K$. The two conjugate choices interchange the logarithms and preserve the property that $d$ is a unit. Finitely many old primes can be excluded. For such a prime $z-1$ is $U$ times a unit and $z+1$ is a unit. This one prime, depending on $p$, therefore attains the ideal $(U^2)$ of normalized trace differences.

In fact $(U^2)$ is the reducibility ideal in the coefficient ring $\Lambda$, allowing arbitrary pairs of extending characters. To see the lower bound, let $I\subset\Lambda$ be a proper ideal such that the normalized trace modulo $I$ is $\chi_++\chi_-$ with the two characters taking $+1,-1$ respectively on complex conjugation $c$. These signs are forced by the residual distinct characters and $2$ invertible. Taking the traces at $g$ and $cg$ shows that the two diagonal matrix entries of every $g$ in the eigenbasis of $c$ are exactly $\chi_+(g)$ and $\chi_-(g)$ modulo $I$. Multiplicativity of the first diagonal at $g,h$ now gives $b(g)c(h)\in I$ for their off-diagonal entries. In (8) both entries generate $(U)$, hence $U^2\in I$. Conversely, modulo $U^2$ every off-diagonal product vanishes, so the two diagonal entries give characters. This proves the claim without a freeness assumption on a modular cohomology module.

The closed $\mathbf Z_p$-algebra of normalized traces is exactly $\mathbf Z_p[[J]]$, $J=U^2/(1+U)$. Indeed it is fixed by $1+U\mapsto(1+U)^{-1}$. The change of parameter to $t=((1+U)-(1+U)^{-1})/2$ has unit linear coefficient and sends the involution to $t\mapsto-t$. Its invariant ring is $\mathbf Z_p[[t^2]]=\mathbf Z_p[[J]]$, since $t^2=J+J^2/4$. For the prime chosen above the trace difference has first coefficient $d^2$ in $J$. This coefficient is a unit, so formal inversion gives the entire invariant ring from that prime. On the marked CM coset the normalized eigenvalue $z$ itself generates $\mathbf Z_p[[U]]$ at the same prime.

For a finite-order specialization of exact order $p^j$, $j>0$, let $O_j=\mathbf Z_p[\zeta_{p^j}]$. Its value of $U$ is $\zeta_{p^j}^{\,b}/(1+p)-1$, with $b$ prime to $p$. This is a uniformizer of $O_j$, because $\zeta_{p^j}^{\,b}-1$ has strictly smaller valuation than $p$. For the trivial character $U=(1+p)^{-1}-1$ generates $p\mathbf Z_p$. It follows in either case that the normalized trace congruence with the Eisenstein representation has exact length **two** in the corresponding DVR, and the oriented eigencharacter congruence has exact length **one**. The same split prime at a fixed $p$ works at all these depths. Formula (8) also proves the length-two assertion for general reducible congruences over each such DVR. These are bounds for the specified induced lattice and its character traces. The original specialization has $U=0$, and the twisted marked summand in that specialization is the constant elliptic line described after (7). Deduction of any analogous bound on its degree-two cup requires an additional map on cohomology.


## 补证：The true modular-unit Hecke quotient and simultaneous seven-isogeny action on the Kato symbol

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-eisenstein-modular-unit-quotient-giving-the-original-elliptic-cup-and-its-complete-hecke-correspondence-at-seven.md)。以下保留全部证明正文。

# The Eisenstein modular-unit quotient giving the original elliptic cup and its complete Hecke correspondence at seven

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and $p>7$ be a good ordinary split nonanomalous study prime. Put $\mathfrak p=(\pi)$, $\pi\bar\pi=p$, $T=T_{\mathfrak p}E$, $W=T^{-1}$ and $\bar T=W(1)$. Write $\psi$ for the character on $T$ and $v_0=\pi/\bar\pi$. Use arithmetic Frobenius. An ideal prime to the conductor acts on prime-to-ideal torsion by its CM Hecke character. In particular the ideal $(d)$ of a positive rational integer prime to $90p$ acts by $[\chi_K(d)d]$, since the CM form of $E/\mathbf Q$ has trivial nebentype.

Use [the original marked elliptic cup and its two CM sections](../notes/2026-12-10-the-original-marked-elliptic-cup-as-a-difference-of-two-cm-specializations-of-katos-siegel-unit-class.md), including its smoothing exclusions and opposite-regulator unit hypothesis whenever asserting primitivity. Set $m=p^n$, $N=90m$, $L_n=K(E[m])$, $M_n=L_nK(E[90])$, and $D_A=A+R_n+\bar R_n$ for the actual $648$ marks $\mathcal A_n$ on $E[90]$. Use the compatible basis $w_n$ of $W(-1)/m$. Evaluations are over the $S$-integers, initially with the additional smoothing primes inverted as in that source. Descent of the cup is over $K$.

## The Hecke quotient of one modular unit

On $Y_1(N)$ take $g_d(E',P)=\theta_s^{E'}([d]P)$ for $s=91$, $(d,N)=1$, and write $g=g_1$. Let $\mathcal U_n$ be the $\mathbf Z_p$-span of these modular units written additively. The scalar diamond $D_d$ sends $P$ to $[d]P$ and acts by pullback. Define
$$
 \Theta_n(d)=\chi_K(d)d^3\bmod p^n,\qquad
 \mathcal B_n=\mathcal U_n\otimes_{\mathbf Z_p[(\mathbf Z/N)^\times],\,\Theta_n}
                                         \mathbf Z/p^n .
$$
This diamond character is even. For $f\in\mathcal U_n$ set
$$
 {\cal E}_n(f)=\frac1{648}\sum_A{\rm Cor}_{M_n/K}
                 \big({\rm Kum}_m(f(E,D_A))\otimes w_n\big).
$$
Its values lie in $H^1(G_{K,S},W/m)$ since the evaluated points have primitive composite conductor and give products of Robert units. For $g$ the value is $b_p\eta_{K,n}$ for a single $p$-adic unit $b_p$ under the opposite-regulator hypothesis.

For $d$ take a positive representative coprime to all necessary conductors. The arithmetic Artin symbol $\sigma$ of $(d)$ on $M_n$ takes $D_A$ to $[\chi_K(d)d]D_A$. The overall sign preserves the modular point up to isomorphism. Thus on each term the diamond is Galois conjugation. As the units are defined over $\mathbf Q$,
$$
 {\rm Cor}\big(\sigma u\otimes w_n\big)
              ={\rm Cor}\big(u\otimes\sigma^{-1}w_n\big)
              =\chi_K(d)d^3\,{\rm Cor}(u\otimes w_n)
$$
by $\psi(\sigma)=\chi_K(d)d$ and $\chi_{\rm cyc}(\sigma)=d^2$. Hence the map descends to $\mathcal B_n$, a cyclic $\mathbf Z/m$ module. Its image contains a generator of the free rank-one $\mathbf Z/m$ module $H^1(G_{K,S},W/m)$. Therefore
$$
           \mathcal B_n\xrightarrow[\ {\cal E}_n\ ]{\ \simeq\ }
                 H^1(G_{K,S},W/m),\qquad
 [g]\longmapsto b_p\eta_{K,n},\qquad
 [g]\longmapsto b_p[v_0]\cup\eta_{K,n}\ \text{after cup with }[v_0]. \tag{1}
$$
The source has order $p^n$, and its generators correspond under coefficient reduction by the original norm relations.

For a prime $\ell\nmid Ns$, use the geometric Hecke operator pulling back along quotient by $H$ and tracing over the $\ell+1$ cyclic subgroups $H\subset E'[\ell]$. On units the trace is multiplicative. Write $\phi_H:E'\to E'/H$. The isogeny norm law gives
$$
 \prod_H\theta_s^{E'/H}(\phi_HP)
   =\prod_H\prod_{D\in H}\theta_s^{E'}(P+D)
   =\theta_s^{E'}(P)^\ell\theta_s^{E'}([\ell]P).
$$
Every nonzero point of $E'[\ell]$ occurs once and $O$ occurs $\ell+1$ times. The same equality at $[d]P$ proves it on all of $\mathcal U_n$. Thus the integral Hecke action on the source of (1) is
$$
                         T_\ell=\ell+\Theta_n(\ell)                    \tag{2}
$$
for every such $\ell$. The full two-section Kato evaluation involves a simultaneous correspondence on both entries. We compute that action at seven below. [Kato, Proposition 1.3(4)](https://smf.emath.fr/system/files/filepdf/AST_2004__295__117_2.pdf#page=7).

For a simultaneous scalar diamond $D_d$ multiplying both marks, the same Galois element differs by the global sign $\chi_K(d)$, again an isomorphism of marked elliptic curves. The eigenvalue $\Theta_n(d)$ therefore holds on the fully corestricted functional for every modular class defined over the original base.

## The actual simultaneous correspondence at seven

For this computation change smoothing to $s'=181$, coprime to $7$, omitting the fixed study prime $181$. Both $s$ and $s'$ are one modulo $90$. Write $u_{n,d}=\prod_A\theta_d(D_A)$ for $d=s,s'$. The symmetrical smoothing identity
$$
  \theta_s(Z)^{s'^2}/\theta_s([s']Z)
       =\theta_{s'}(Z)^{s^2}/\theta_{s'}([s]Z)
$$
gives $(s'^2-s'^3){\cal E}_{n,s}(g_s)=(s^2-s^3){\cal E}_{n,s'}(g_{s'})$ after the indicated norm and twist. This is Kato's smoothing identity with the actions evaluated by the diamond calculation above. Its two factors are units at the remaining study primes. The primitive-axis exponent for $s'$ is $h=s'^2-1$. It is a unit under the stated exclusions, since its prime factors are $2,3,5,7,13$ and the original smoothing already excludes $13$. Thus changing smoothing preserves (1) up to the indicated explicit unit, including after cup with $v_0$.

For each cyclic $H\subset E[7]$ put $E_H=E/H$ and normalize its differential by $\phi_H^*\omega_H=\omega_E$. In the additive coordinate let $c_H$ be the leading coefficient of $\theta_{s'}^{E_H}(z)=c_H z^h+\cdots$. Denote by $F$ the permutation $H\mapsto\pi H$. Multiplication by $\bar\pi$ gives $F^{-1}$ on the subgroups because multiplication by $p$ fixes them. The isogeny $E_H\to E_{F^i H}$ induced by $[\pi^i]$ has derivative $\pi^i$ and kernel $\phi_H(E[\pi^i])$. The norm law and leading terms at the origin yield
$$
 \prod_{0\ne D\in\phi_H(E[\pi^i])}\theta_{s'}^{E_H}(D)
                    =\pi^{ih}c_{F^iH}/c_H .
$$
Divide the formula at $i=n$ by that at $i=n-1$ to get the product over primitive points. Do the same for $\bar\pi$ and use that negation permutes primitive points. The ratio of the two primitive products is
$$
     v_0^h\frac{c_{F^nH}c_{F^{1-n}H}}{c_{F^{n-1}H}c_{F^{-n}H}}.       \tag{3}
$$
The order of $(\mathcal O_K/7)^\times$ modulo rational scalars is six, since $7$ splits. The image of $\mu_6$ has order three, since its rational scalar elements are $\{\pm1\}$. Hence $F^2$ takes every $H$ to $uH$ for some $u\in\mu_6$. The induced isomorphism of quotients has derivative $u$, and $u^h=1$. Consequently $c_{uH}=c_H$. Both numerator factors in (3) cancel with the denominator. The ratio is exactly $v_0^h$ for each of the eight kernels, including kernels not preserved by $\pi$.

Let $z=\{g_{s',1},g_{s',2}\}$ be the original Kato symbol of the two universal marks on $Y(m,N)$ with this smoothing. Denote the original difference of evaluations on $P^\pm_{A,t}$, summed and corestricted with $w_n$ as in (1), by $\mathcal L_n$. For $T_7 z$ the two entries are evaluated after **the same** $\phi_H$. For each $H$ the second entry at $D_A$ is independent of $t$ and the two signs. The ratio of first entries over $t$ is (3), independent of $H$ and $A$. Thus bilinearity followed by the seven-isogeny norm on the second entry gives
$$
  \sum_{A,t,H}\big((\phi_HP^+_{A,t})^*-(\phi_HP^-_{A,t})^*\big)z
     =\{v_0^h,u_{n,s'}^{\,7}\sigma_{(7)}u_{n,s'}\}.                 \tag{4}
$$
This calculation may first be made after adjoining $E[7]$. Over $K$ its Galois group is contained in $(\mathcal O_K/7)^\times$, of order $36$. Thus restriction is injective at $p>7$ and the symmetric sum descends. The étale correspondence is pullback along quotient followed by trace over the choices of $H$, with no division by $7$. The Tate twist uses the inverse action on $w_n$ in corestriction. Since $\chi_K(7)=1$, (4) yields
$$
     {\cal L}_n(T_7z)=350\,{\cal L}_n(z),\qquad
     {\cal L}_n\big((T_7-14)z/336\big)={\cal L}_n(z).               \tag{5}
$$
In particular the actual $\bar T/m$ cup can be calculated using a representative mapping to zero in every integral quotient where $T_7=14$. Equation (5) is asserted on the indicated symbol, while (2) holds on every element of its one-unit module.

The inversions of $s'$ and $7$ in proving (4) cause no loss after descending to $K$ for all sufficiently large study primes. In the localization sequence the additional kernel comes from $H^0(k_v,\bar T/m(-1))=H^0(k_v,W/m)$ at the finitely many added places. A Frobenius eigenvalue there has complex absolute value different from one. Its difference from one is a fixed nonzero algebraic integer (or quotient with fixed denominator for the inverse character), thus a unit at all but finitely many study primes. At primes retained without this additional unit check the equalities hold in the common enlarged integer base. No injectivity assertion at these added places over $M_n$ is needed.

## The matching critical Eisenstein series

Let $\Lambda=\mathbf Z_p[[1+p\mathbf Z_p]]$, and write $\omega$ for the Teichmüller character and $\langle x\rangle=x/\omega(x)$. Define the even Dirichlet group-ring character
$$
     \Theta_\Lambda=\chi_K\,\omega(\chi_{\rm cyc})^3
                                    [\langle\chi_{\rm cyc}\rangle]^3.
$$
Use the value zero on indices divisible by $3p$. The normalized series with coefficient at $n$ equal to $\sum_{b\mid n}\Theta_\Lambda(b)n/b$ and constant zero specializes at every finite character to the classical weight-two Eisenstein series $E_{2,\Theta,1}$. Here the first character has exact conductor $3p^j$, with $j=1$ on the trivial principal-unit character and $p^j$ the conductor of that character otherwise. Its tame component $\omega^3$ is nontrivial for $p>7$, and cubing preserves the conductor of a wild character. These forms occur at the indicated levels. The order of the two Dirichlet characters matters: their $U_p$ eigenvalue here is $p$. Away from $3p$ the eigenvalue is $\ell+\Theta_\Lambda(\ell)$. The central diamond acts by $\Theta_\Lambda$. Under $[u]\mapsto u\bmod p^n$ these are precisely the integral operators on (1).

Under $[u]\mapsto u$ the entire series is
$$
            \vartheta(1-p^2V_p) E_{3,1,\chi_K},\qquad
            \vartheta=q\,d/dq .                                       \tag{6}
$$
Indeed the positive coefficients of $E_{3,1,\chi_K}$ are $\sum_{b\mid n}\chi_K(b)b^2$, and $\chi_K(p)=1$. Omitting the $b$ divisible by $p$ gives the inside series up to its constant, annihilated by $\vartheta$. At all finite levels the abstract Eisenstein coefficient lattice has semisimplification $\mathbf Z_p(1)\oplus\Theta$ over its coefficient ring. On restriction to $K$ and twisting by $\psi^{-1}$ the first character is $\bar\psi$, the original degree-two target. In (1) the base Kummer factor of the elliptic unit contributes one of the two Tate twists before tensoring with $W(-1)$.

This also separates (1) from [the odd critical CM carrier](../notes/2026-12-10-the-odd-critical-cm-carrier-of-the-marked-elliptic-cup-and-its-integral-eisenstein-specialization.md). At $7$ the latter has residual Hecke eigenvalue $14$ and residual scalar diamond $7$. A determinant twist with value $t$ at $7$ that matches the full central diamond must satisfy $7t^2=7^3$ in the residue field. Hence $t=\pm7$, and its Hecke eigenvalue is $\pm98$. The differences from $350$ are $252$ and $448$, both units at every $p>7$. The separated modular-unit factor (1) therefore has a different residual Hecke character even after matching the center by such a twist. This comparison identifies the true boundary constituent of the evaluation. The possible annihilator of $[v_0]\cup\eta_{K,n}$ inside its source (1) still has to be determined.


## 补证：Both global extension directions and the marked generator of the matched Eisenstein line

完整补证原稿见 [来源笔记](../notes/2026-12-10-both-global-extension-directions-of-the-matched-eisenstein-system-and-its-original-elliptic-unit-generator.md)。以下保留全部证明正文。

# Both global extension directions of the matched Eisenstein representation and its original elliptic-unit generator

Use the correct geometric diamond and Hecke values on [the modular-unit source of the original elliptic cup](../notes/2026-12-10-the-eisenstein-modular-unit-quotient-giving-the-original-elliptic-cup-and-its-complete-hecke-correspondence-at-seven.md). Write $K=\mathbf Q(\sqrt{-3})$, $\chi=\chi_K$, $\kappa=\chi_{\rm cyc}$, $\Lambda=\mathbf Z_p[[1+p\mathbf Z_p]]$, and
$$
       D=\chi\,\omega(\kappa)^3[\langle\kappa\rangle]^3,\qquad
       A=\kappa D^{-1},\qquad B=D\kappa^{-1}.
$$
Here $D$ and $\kappa$ are the two characters of the matched Eisenstein representation. Thus $A$ and $B$ are the coefficients of its two extension directions. Specialization at $[u]\mapsto u$ gives $\chi\kappa^3$ for $D$, and $\chi\kappa^2$ for $B$. The results about these characters below hold for all sufficiently large split primes $p$, with fixed tame ramification allowed. They require no hypothesis on the opposite elliptic regulator. The fixed group in which the original cup takes values is specified at the end.

## The entire integral extension modules

Take $S$ to contain $p$, infinity, and the fixed tame primes $2,3,5$. Enlarging this by fixed further primes only enlarges the finite exceptional set. With Tate cochains at real places the claims are
$$
 \begin{split}
  R\Gamma(G_{\mathbf Q,S},\Lambda(D))&=0,\\
  R\Gamma_c(G_{\mathbf Q,S},\Lambda(A))&=0,\\
  R\Gamma(G_{\mathbf Q,S},\Lambda(B))&\simeq\Lambda[-1].
 \end{split}                                                       \tag{1}
$$
The last isomorphism can be generated by a twist of the same original elliptic units used for the elliptic cup. These assertions persist under derived scalar extension to every finite layer, including nonsemisimple group rings.

For the residual calculation, the minus parts over $K$ compute the $\chi$-twists over $\mathbf Q$ since $2$ is invertible. At twists $k=2,3$ and odd $p$, the Quillen–Lichtenbaum comparison identifies integral $H^1,H^2$ of the $S$-integers with the $p$-adic completions of $K_{2k-1},K_{2k-2}$, respectively. Adding the places above the varying $p$ leaves these completions unchanged: the positive even $K$-groups of their residue fields vanish and the positive odd ones have order prime to $p$. At each fixed old prime all contributing residue groups have fixed finite order. The even $K$-groups of the ring of integers are finite. The ranks of $K_5(\mathcal O_K)$ and $K_5(\mathbf Z)$ are both one and restriction is injective rationally by transfer. Hence the minus part of $K_5(\mathcal O_K)$ is finite. For $K_3$ the ranks are one and zero, so the entire rational line over $K$ is minus. Discard the fixed prime divisors of the finite groups and torsion in these statements. [Weibel, The K-book, IV §1 and VI §§4,8](https://sites.math.rutgers.edu/~weibel/Kbook.html).

It follows by the coefficient exact sequences that the residual complex with character $\chi\omega^3$ is zero, and with $\chi\omega^2$ it has just one copy of $\mathbf F_p$ in degree one. Global cochains with the displayed free rank-one $\Lambda$-adic characters are perfect, and their derived reduction is the corresponding finite global cochain complex. Equivalently one can reduce a minimal finite free model over the complete local ring. The reduced models just computed force the first and third identities of (1). For the middle identity one can first apply finite Poitou–Tate duality to the residual character $A\bmod\mathfrak m$: its dual Tate twist is $D\bmod\mathfrak m$. Apply the same base change and minimality to compact cochains. The use of duality on the finite residual complex avoids any convention about involution on an Iwasawa coefficient. [Lim and Sharifi, Nekovář duality over $p$-adic Lie extensions](https://arxiv.org/abs/1104.1230).

At $p$ the residual character $A$ on inertia is $\omega^{-2}$, with dual $\omega^3$. Both have no invariants. The residual local Euler characteristic yields precisely one degree-one dimension. The same minimal-model argument gives one free local $\Lambda$ in that degree. At the fixed tame primes all local complexes for $A$ vanish for sufficiently large $p$: at $3$ the quadratic inertia is nontrivial, and at other primes the two residual unramified Frobenius eigenvalues are reductions of $\chi(\ell)\ell^{-2}$ and $\chi(\ell)\ell^3$, both different from one rationally. Therefore restriction induces
$$
                  H^1(G_{\mathbf Q,S},\Lambda(A))
                       \ \simeq\ H^1(\mathbf Q_p,\Lambda(A))          \tag{2}
$$
and the same identity at finite depths. In particular an extension of $D$ by $\kappa$ with these ramification conditions that splits at $p$ splits globally. This statement is uniform in the wild character and the study primes just specified.

## A generator from the original 648 Robert values

Set $L_n=K(E[p^n])$, $F_n=K(\mu_{p^n})\subset L_n$. Use the actual norm-compatible $u_n$ from [the original marked Kato element](../notes/2026-12-10-the-original-marked-elliptic-cup-as-a-difference-of-two-cm-specializations-of-katos-siegel-unit-class.md). Set $U_n=N_{L_n/F_n}u_n$. Thus $U_n$ is the norm from $K(90p^n)$ to $F_n$ of the primitive original smoothed Robert value, and the $U_n$ are norm compatible. The next assertion does not require that the different specialization giving $\eta_K$ is primitive.

At depth one put $\Delta=\operatorname{Gal}(F_1/K)$ and $\tau=\omega^{-1}$ on $\Delta$. We check that $e_\tau U_1$ generates its integral unit line. First $H^2(G_{K,S},\mathbf F_p(2))=0$ for all sufficiently large $p$, by the same fixed finite $K_2(\mathcal O_K)$ argument including both conjugation signs. Restriction to $F_1$ is exact on $\Delta$-invariants. Fixing a basis of the second Tate factor, the $S$-integer Kummer sequence injects the $\tau$-part of $\operatorname{Pic}(\mathcal O_{F_1,S})/p$ into this group. The $S$-divisor modules have zero $\tau$-component. At the primes over $p$ inertia maps onto $\Delta$. At the old primes the residue norms over $K$ are $4,3,25$, and none is $1\bmod p$ for large $p$. Hence $e_\tau\operatorname{Cl}(F_1)[p^\infty]=0$. The unit lattice at $\tau$ has rank one: over the unique complex place of $K$ the set of complex places of $F_1$ is a free $\Delta$-orbit. Its $p$-power roots of unity have Teichmüller character $\omega\ne\tau$.

The finite Gras theorem for elliptic units now gives generation of this unit line by elliptic units. To identify the particular value, the conductor of $\tau$ over $K$ is $\mathfrak p\bar{\mathfrak p}$. Each inertia factor maps onto $\Delta$ and $\tau$ is trivial on old inertia. In the definition by norms of Robert values, a modulus missing either $p$ prime has zero $\tau$-part. At the conductor itself the primitive marks are conjugate and the $\tau$-part of all their norms is generated by a single smoothed primitive norm. Higher moduli give group-ring multiples by the distribution law. Other smoothings give integral multiples of the chosen one since its smoothing factor is a unit. Indeed at $s=91$ this is $s^2-\tau((s))$ or the inverse-Frobenius variant, and $\tau((s))\bmod p=s^{-2}$. For the convention that uses $\tau((s))^{-1}$ instead, the Teichmüller value is congruent to $s^2$; the actual smoothing relation on unit functions is $s^2-[s]$, with $[s]$ acting by the arithmetic Artin symbol of $(s)$ because $s=1\bmod90$. Thus it is the former value $s^2-s^{-2}$ that is relevant here, excluding only divisors of the fixed nonzero integer $s^4-1$ and of $s$. The norm down from the actual modulus $(90)p$ to the conductor $p$ has just the usual factors $1-\operatorname{Fr}_{\lambda}^{-1}$ for the extra prime divisors. Their reductions act by $1-N\lambda$ up to units for $N\lambda=4,3,25$. Repeated occurrences of the same extra prime add no further Euler factor. No stabilizer of a primitive mark enters once the two primes above $p$ are present. This verifies that $e_\tau U_1$ itself is primitive. [Kato, §§15.4–15.5](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=137). [Oukhaba and Viguié, §4](https://arxiv.org/pdf/1102.0903).

For $C_n=(\mathbf Z/p^n)[(1+p\mathbf Z_p)/(1+p^n\mathbf Z_p)]$ the rank-one coefficient $C_n(B)(-1)$ is constant over $F_n$. Choose the compatible basis which at $[u]\mapsto u$ restricts over $K$ to a compatible generator of $\mathbf Z_p(1)$. Fix the basis of the quadratic sign line. Define
$$
    b_n^{\rm ell}=\tfrac12\,{\rm Cor}_{F_n/\mathbf Q}
          \big({\rm Kum}_{p^n}(U_n)\otimes w_{B,n}\big)
              \in H^1(G_{\mathbf Q,S},C_n(B)).                        \tag{3}
$$
Reduction and transitivity of the norm give compatible classes. These coefficient quotients are cofinal, yielding $b^{\rm ell}\in H^1(G_{\mathbf Q,S},\Lambda(B))$. At the residual coefficient, the basis restricted to $\Delta$ has character $\omega$, so the $\tau$-projection is exactly the one selected by corestriction. The other sign in descent from $K$ causes no loss. For any unit of this CM field the quotient by its complex conjugate is a root of unity, by the absolute values of its conjugates and Kronecker's theorem. The $\tau$-projection removes its $p$-primary root part. On the two twists making up $B(-1)\bmod\mathfrak m=\chi\omega$ complex conjugation acts by $+1$. Therefore (3) has nonzero reduction, with the factors $2$ and $|\Delta|$ invertible. By (1) and Nakayama it is a basis of the entire $\Lambda$-module.

This proves that the full two-variable elliptic unit from the marked curve gives two actual lines: its original inverse specialization gives $\eta_K$ under the opposite-unit hypothesis, while its cyclotomic norm and the different twist (3) generate the matched Eisenstein extension for all sufficiently large split $p$. These are different tame characters even at depth one.

## The fixed motivic value on the same line

In (3) replace $U_n$ by $1-\zeta_3\zeta_{p^n}$, with compatible roots. These are global units and are norm compatible since $p=1\bmod3$. Denote the resulting class by $b^{\rm cyc}$. Let $\epsilon_2(\zeta_3)$ be the fixed motivic cyclotomic element of Huber and Wildeshaus. Under descent to the $\chi$-part, the exact specialization over $\mathbf Q_p$ is
$$
         {\rm sp}(b^{\rm cyc})
              =(1-p)\,r_p\big(e^-\epsilon_2(\zeta_3)\big).            \tag{4}
$$
We identify the left side with its restriction to $K$ and use the basis of (3). To verify the factor, their Corollary 9.7 with $d=3$ and $n=1$ uses the sum over all roots $\alpha^{p^r}=\zeta_3$, with coefficient $\alpha^3/3$ in additive Tate notation. Writing $\alpha=\zeta_3\zeta_{p^r}^t$ this is $t\zeta_{p^r}$. The terms with $p\nmid t$ give precisely the primitive Galois trace in (3) restricted to $K$, before $e^-$. For $v_p(t)=j<r$ they instead give the corresponding primitive trace at $r-j$ embedded by multiplication by $p^j$ in the level-$r$ coefficient. Indeed the Kummer factor reduces at $p^{r-j}$ once the second factor has acquired $p^j$. Corestriction from the orbit field at $r-j$ is the orbit sum. The term $t=0$ has coefficient zero. Norm compatibility of the primitive traces shows that summing these contributions gives the factor $\sum_{j=0}^{r-1}p^j=(1-p)^{-1}\bmod p^r$ multiplying the primitive class. The half corestriction to $\mathbf Q$ in (3) precisely projects to $e^-=(1-c)/2$ over $K$ after removing the quadratic coefficient. This proves (4). [Huber and Wildeshaus, Corollaries 9.6 and 9.7](https://ems.press/journals/dm/articles/14271120).

This fixed class spans $K_3(\mathcal O_K)^-\otimes\mathbf Q$. Its real regulator by the same Corollary 9.6 is the imaginary part of $-\operatorname{Li}_2(\zeta_3)$. The series for the opposite sign is
$$
      (\sqrt3/2)\sum_{j\ge0}\big((3j+1)^{-2}-(3j+2)^{-2}\big)>0 .
$$
The field class belongs to the rational integral lattice: the localization boundary for $K_3$ lands in $K_2$ of finite fields, which vanishes. A fixed nonzero rational multiple of a generator of a fixed rank-one lattice is primitive at all sufficiently large primes. The integral comparison used in (1), and the factor $1-p$, therefore make (4) a basis at those primes. Reduction at the closed point of $\Lambda$ and Nakayama show that $b^{\rm cyc}$ itself generates the full module, just as $b^{\rm ell}$ does. In particular the two full classes differ by an element of $\Lambda^\times$. This statement does not identify that unit with a constant.

## Which Selmer group the original cup measures

Let $T_a=T/p^aT$ and
$$
  X_a=\ker\big(H^1(G_{K,S},T_a)\longrightarrow
                    \bigoplus_{w\in S}H^1(K_w,T_a)\big).
$$
On the nonanomalous split ray all the local $H^2(K_w,\bar T_a)$ at $S$ vanish. Poitou–Tate identifies $H^2(G_{K,S},\bar T_a)$ with $X_a^\vee$. The original $[v_0]\cup\eta_{K,a}$ is one member of this dual. Its primitivity would give a single surjection $X_a\to\mathbf Z/p^a$. Auxiliary framed classes can separate the entire unrestricted or usual group, but the original $p$-unit has no such local frame at $p$. The group $H^2_{0,\emptyset}(K,T(1))$ testing lifts of reversed $T$-classes has a different coefficient and local condition.

Write $X$ for the corresponding rational strict group and $b$ for the rational functional of the original cup. By CM induction and Shapiro the usual Selmer group on the chosen line over $K$ is that of $E/\mathbf Q$. The ordinary $\mathfrak p$-local finite line is spanned by the image of rational Mordell–Weil points, and the conjugate finite line is zero. The first assertion follows from the nonzero formal logarithm of a nontorsion point in the chosen embedding, and the latter from the unramified conjugate CM line and its nontrivial Frobenius. The old local groups vanish. The two independent rational points span the rank-two Mordell–Weil space for this curve. Subtracting a rational Mordell–Weil class to annul the one local coordinate gives the exact sequence
$$
          0\longrightarrow {\rm MW}_{\rm str}\simeq\mathbf Q_p
               \longrightarrow X\longrightarrow
                           V_p\Sha(E/\mathbf Q)\longrightarrow0.      \tag{5}
$$
Here the rationalization uses the Tate module of the usual primary group; no finite-depth local saturation is needed. If $b$ is nonzero on this strict Mordell–Weil line, its kernel maps isomorphically to $V_p\Sha$. If it kills that line and is nonzero on $X$, it detects an additional Sha direction. If the entire rational dual $X^\vee$ is generated by $b$, its dimension is at most one, and (5) gives finiteness of the usual primary group. Finiteness alone need not show that this particular functional is nonzero. The estimates (1)–(4) concern the two scalar extension directions of the correct Eisenstein system over $\mathbf Q$. Restriction to $K$ and a common twist of both characters do not change their ratio. At the closed point their ratios restrict to $\omega^{\pm2}$, whereas the Kummer extension giving the original map from $W$ to $\bar T$ has ratio $\omega$. For $p>7$ these distinct tame characters rule out identifying these extensions by a common twist. The fixed motivic generator in (4) and the common elliptic input in (3) have not furnished a bound for the complementary functionals in (5).


## 补证：The exact Stickelberger multiplier and fixed motivic specialization of the 648 point norm

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-stickelberger-multiplier-of-the-marked-elliptic-units-and-its-fixed-cyclotomic-regulator.md)。以下保留全部证明正文。

# The Stickelberger multiplier of the marked elliptic units and its fixed cyclotomic regulator

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $p>7$ be split in $K$, prime to $s=91$. Use the cyclotomic norm $U_n$ and the matched Eisenstein extension classes $b^{\rm ell},b^{\rm cyc}$ of [the two extension directions](../notes/2026-12-10-both-global-extension-directions-of-the-matched-eisenstein-system-and-its-original-elliptic-unit-generator.md). We determine their whole multiplier on the indicated tame component. Fix $E(\mathbf C)=\mathbf C/\Omega\mathcal O_K$ with positive CM action. Choose the compatible generators of the two CM axes by projecting $\Omega/p^n$ to them. Write $\zeta_m=\exp(2\pi i/m)$ and $F_n=K(\mu_{p^n})$. Use these same roots in the circular unit and the Tate coefficient. The 648 old points form the full original orbit and their inverses under $[p^n]$ are taken in $E[90]$.

Write $\Gamma^\times=\mathbf Z_p^\times$ and $[a]$ for arithmetic action on $\mu_{p^\infty}$. Let $e=e_{\omega^{-1}}$ be the tame idempotent for field action. We use additive notation on units tensored with $\mathbf Z_p$. Put $c_n=1-\zeta_3\zeta_{p^n}$, $f=90$, and define
$$
  \mathcal B_n=-\sum_{\substack{1\le a<p^n\\p\nmid a}}
            (a/p^n-1/2)[a]^{-1}.
$$
The $e\mathcal B_n$ give one bounded distribution $\mathcal B$ in $e\mathbf Z_p[[\Gamma^\times]]$. We prove at every depth
$$
 eU_n=\mathcal M c_n,\qquad
 \mathcal M=\frac{[f^2][3]^{-1}}{2}
        (s^2-[s^2])\prod_{d\in\{4,3,25\}}(1-[d]^{-1})\,\mathcal B .
 \tag{1}
$$
An element of the completed group ring acts through the layer in use. Specializing the matched line to $\chi_K\mathbf Z_p(2)$ gives
$$
 {\rm sp}\,b^{\rm ell}
     =\frac{s^2-s^{-2}}{450}(1-p)^2
           r_p\big(e^-\epsilon_2(\zeta_3)\big).
 \tag{2}
$$
The right side uses the fixed cyclotomic $K_3$ element with the normalization in the linked comparison. Multiplying the compatible primitive $p$-mark by $v\in(\mathcal O_K\otimes\mathbf Z_p)^\times$ multiplies (1)'s multiplier by $[N v]$.

## The two finite logarithm formulas

For a primitive character $\rho$ of $(\mathbf Z/p^n)^\times$ with $\rho(-1)=-1$ put $S_\rho(u)=\sum_a\rho(a)\log|\sigma_a u|$. Here $\sigma_a$ fixes $\zeta_3$ and acts by $a$ on $\zeta_{p^n}$. We use ordinary complex modulus, so $S_\rho([d]u)=\rho(d)^{-1}S_\rho(u)$. Write $\chi=\chi_K$. Then
$$
 S_\rho(c_n)=-\rho(3)^{-1} L'(0,\rho\chi).
 \tag{3}
$$
Indeed $\rho\chi$ is primitive and even. Hurwitz's derivative at zero and the reflection identity for the gamma function give $L'(0,\rho\chi)=-\tfrac12\sum_b(\rho\chi)(b)\log|1-\zeta_{3p^n}^b|$. The root $\zeta_3\zeta_{p^n}$ has exponent $p^n+3$ at modulus $3p^n$, and $(\rho\chi)(p^n+3)=\rho(3)$ since $p=1\bmod3$. Replacing the action on $\zeta_3$ by inversion gives a second copy of $S_\rho(c_n)$ by oddness of $\rho$. The primitive functional equation and nonvanishing at one give $L'(0,\rho\chi)\ne0$.

For the canonical elliptic mark $\Omega/(fp^n)$ we have
$$
 S_\rho\!\left(N_{K(fp^n)/F_n}\theta_s(\Omega/(fp^n))\right)
 =-\tfrac12(s^2-\rho(s^2)^{-1})
       \prod_{d\in\{4,3,25\}}(1-\rho(d))L(0,\rho)L'(0,\rho\chi).
 \tag{4}
$$
We check the logarithm normalization directly. For $z$ off the lattice $\mathcal O_K$, let $J_z(t)=\sum_{a\in\mathcal O_K}|z+a|^{-2t}$ with its Epstein continuation. Its residue at $t=1$ is independent of $z$. Its derivative at zero has singular part $-2\log|z|$ near the origin. Away from the lattice the ordinary Laplacian gives $4t^2 J_z(t+1)$ first for $\Re(t)>1$, so $\Delta J'_z(0)$ is constant. Consequently $s^2J'_z(0)-J'_{sz}(0)$ and $-2\log|\theta_s(\Omega z)|$ differ by a constant on the torus. Indeed their singular parts at every $s$-division point agree by the divisor $s^2[0]-E[s]$. This verifies the factor of two in ordinary real logarithms. For the Epstein continuation and the CM-pair convention $(\mathbf C/(fp^n)\mathcal O_K,1)$ see [Kato, §§3.8 and 15.3–15.5](https://www.numdam.org/item/AST_2004__295__117_0.pdf#page=137).

Sum over primitive residues $a\bmod fp^n$ modulo the six units with weight $\rho(Na)$. This is the ray Galois sum since $h_K=1$. The constant drops out. The sum of $J_{a/(fp^n)}(t)$ with these weights equals $(fp^n)^{2t}L_{K,fp^n}(\rho\circ N,t)$. Replacing $a$ by $sa$ contributes $\rho(s^2)^{-1}$. Artin factorization gives $L(t,\rho)L(t,\rho\chi)$ times the three factors $1-\rho(d)d^{-t}$ for the omitted primes at $2,3,5$, of norms $4,3,25$. Both primes above $p$ ramify in $\rho\circ N$. The zero of the even factor removes derivatives of the finite corrections and the lattice scale at zero. This proves (4) for the theta value itself.

Choose one primitive old mark $\Omega a_0/f$. Its old inverse is $\Omega a_n/f$ with $p^na_n=a_0\bmod f$. The original composite mark thus has numerator $p^na_n+f$ over $fp^n$. The numerator is an old unit and equals $f\bmod p^n$. CM reciprocity identifies this change with arithmetic Artin action on the canonical value, of index $f^2$ over $F_n/K$. After this action the norm in (4) is $U_n$. The full 648 conjugates occur in this norm with no additional old degree multiplier. Combining (3) and (4) gives
$$
 \frac{S_\rho(U_n)}{S_\rho(c_n)}
 =\tfrac12\rho(3/f^2)
       (s^2-\rho(s^2)^{-1})\!
       \prod_{d\in\{4,3,25\}}(1-\rho(d))\,L(0,\rho).
 \tag{5}
$$
For an imprimitive odd character at layer $n$, apply (5) at its conductor $p^j$ using the exact norms of both units to layer $j$.

## Boundedness and integral specialization

The distributions $\mathcal B_n$ are compatible by the distribution identity for $x-1/2$. For $c=2$ the coefficients of $(c-[c])\mathcal B_n$ at $[a]^{-1}$ are $-\lfloor ca/p^n\rfloor+(c-1)/2$. They are $p$-integral and $c-[c]$ is invertible on the $e$-part, since its value $c-c^{-1}$ in the residue field of $e\mathbf Z_p[[\Gamma^\times]]$ is nonzero. This proves boundedness. In a logarithm row $S_\rho$ the unsmoothed distribution takes the value $-\sum_a(a/p^j-1/2)\rho(a)=L(0,\rho)$ at the conductor. The primitive and imprimitive tests in (5) therefore give all Fourier components of (1) selected by $e$. To descend the equality to units, the embeddings of $F_n$ extending the fixed embedding of $K$ give one representative of each complex pair. Their absolute logarithms detect ordinary units modulo roots of unity, also after extension of scalars on the unit lattice. One can first multiply the rational finite-level operators by a common denominator and apply this fact simultaneously on all odd characters, and then extend scalars to $\mathbf Q_p$ and project by $e$. Integrality follows because the resulting operators are integral and the projected units are torsion free: the only possible $p$-primary roots have tame character $\omega$, distinct from $\omega^{-1}$. This proves (1) in the indicated integral unit group.

On Kummer classes use the same twisted corestriction as in the construction of $b^{\rm ell}$. An action $[a]$ on the unit becomes multiplication by $B(-1)(a)^{-1}$ on the corestricted line. At the arithmetic specialization this is $a^{-1}$ for action over $K$. To compute $\operatorname{sp}\mathcal B$, put $M=p^n$, take $1\le a<M$ prime to $p$, and write $r_a=ca-M\lfloor ca/M\rfloor$. The $r_a$ permute the same indices. Equating the sums of their squares gives
$$
 \sum_a a\lfloor ca/M\rfloor
 =\frac{c^2-1}{2cM}\sum_a a^2
       +\frac{M}{2c}\sum_a\lfloor ca/M\rfloor^2 .
$$
The second term on the right tends to zero $p$-adically, as does $\sum_a a$. The sum of squares over the units divided by $M$ tends to $(1-p)/6$, by subtracting the multiples of $p$ from the full sum. Evaluating the bounded smoothed distribution and dividing by $c-c^{-1}$ gives $\operatorname{sp}\mathcal B=-(1-p)/12$. The old factors contribute $(-3)(-2)(-24)=-144$ and the change of marks and cyclotomic root contributes $3/f^2$. Thus $\operatorname{sp}\mathcal M=(1-p)(s^2-s^{-2})/450$. The preceding matched-extension proof identifies $\operatorname{sp} b^{\rm cyc}$ with $(1-p)r_p(e^-\epsilon_2(\zeta_3))$ by [Huber and Wildeshaus, Corollaries 9.6 and 9.7](https://ems.press/journals/dm/articles/14271120). This proves (2). The fixed nonzero motivic class generates its rank-one lattice away from finitely many primes. The multiplier in (1) is a unit for all sufficiently large split primes.

For the inverse elliptic specialization defining the original compact obstruction $[v_0]\cup\eta_{K,a}$, its unit weight restricted to $\operatorname{Gal}(L_1/F_1)$ is nontrivial. In the two split inertia coordinates $x,y$, the determinant $xy$ is trivial on this subgroup and $x^{-1}(xy)^{-1}$ remains nontrivial. An element of the tame subgroup of order prime to $p$ already witnesses this. Its norm operator is zero on that character integrally at every wild depth. Thus (1) measures an arithmetic factor of the original norm-compatible units and (2) identifies a common motivic specialization as $p$ varies. The usual strict Selmer quotient requires the other tame specialization from the same units.
