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
