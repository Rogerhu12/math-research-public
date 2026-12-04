# R2 — The original Mazur–Tate elements at arbitrary good squarefree tame conductors

**Proved intermediate result.** For either original $E=E_{137},E_{219}$, fix a sufficiently large ordinary $p$. Let $m$ be squarefree, prime to the curve conductors, with each $\ell\mid m$ congruent to $1\bmod p$. Choose cyclic $p$-quotients $P_\ell$ of $(\mathbf Z/\ell)^\times$ with orders $e_\ell>1$, and put $P_m=\prod P_\ell$, $R_m=\mathbf Z_p[P_m]$, $I_m=\ker\operatorname{aug}$. Then the original Mazur–Tate element satisfies
$$
 \Theta_{E,m}\ \in\ \operatorname{Fitt}_{R_m}X
   =I_m^s\prod_i(I_m,p^{a_i}),\qquad
 X=\operatorname{Sel}_{p^\infty}(E/\mathbf Q)^\vee
   \simeq\mathbf Z_p^s\oplus\bigoplus_i\mathbf Z/p^{a_i}.
$$
All $P_m$ act trivially on this ground group. The auxiliary primes may be split or inert in $K=\mathbf Q(i)$ and may satisfy $a_\ell\equiv2\bmod p$. A nonzero $T_qT_r$ coordinate for distinct $q,r\mid m$ implies original usual finiteness, even if neither single auxiliary quadratic coordinate detects it.

The composite-conductor weak augmentation bound was already supplied by private Mazur–Tate R88 (1.1), used in [session c9c9d1e4 R1](../../Astra-ShaPair-c9c9d1e4-20261205/results/R1-all-odd-primes-and-full-progression-original-cycle.md). The additional conclusion here retains every finite elementary divisor of the ground usual Selmer group, with an explicit integral imprimitive comparison and the true mixed absolute cycle. It does not prove infinitely many nonzero readings.

## Finite integral theorem

We retain the periods, CM type and Artin convention of [#52 R37](../../Astra-ShaPair-94578025-20261204/results/R37-original-finite-mazur-tate-and-the-usual-selmer-fitting-ideal.md). Let $L=KM(m)$ where $M(m)$ is the real abelian $p$-extension of $\mathbf Q$ cut out by $P_m$. Then $\operatorname{Gal}(L/K)=P_m$. In Takenori Kataoka, *Fitting Ideals in Two-variable Equivariant Iwasawa Theory and an Application to CM Elliptic Curves*, Tokyo J. Math. **45** (2022), 237–261, Theorem 1.4 and Definitions 2.6, 2.14, 6.5, take $S$ to consist of $\mathfrak p$, all old bad places and every place over $m$, and $\Sigma=S\cup\{\bar{\mathfrak p}\}$. This contains all ramification required by the finite theorem. [Author's text, pp. 3, 6–8, 19–20](https://arxiv.org/pdf/2008.02967).

As in #52 R37, the $\mathfrak p$-adic CM residual character is nontrivial on Frobenius at $\bar{\mathfrak p}$: $\alpha\equiv a_p\bmod p$ for the unit root, and $\alpha\not\equiv1$ for all sufficiently large $p$ by Hasse and rational two-torsion. Its prime-to-$p$ part remains nontrivial and fixes $L$. Before the final twist, the selected prime-to-$p$ idempotent therefore kills the single permutation module at $\Sigma\setminus S=\{\bar{\mathfrak p}\}$ and its augmentation quotient. This removes the shifted factor on that component of the product, as required by Remark 1.5. Thus over the completed maximal unramified integers $W$ the **projected analytic generator** $H_m$ of Definition 2.14 lies in the imprimitive dual Fitting ideal. At $v\nmid p$ the divisible primary Kummer image is zero, and at $\bar{\mathfrak p}$ it is zero because the formal multiplication by $\pi$ is invertible and the residue group is finite. Degree-two descent exchanges the CM components, and restriction $K\to L$ is injective because $E[\mathfrak p](L)=0$ by the same residual character. Consequently the imprimitive dual surjects onto $X$. With the original period pair the fixed scalar $c_{p,E}$ and the element $U_{p,m}=(1-\alpha^{-1}[p])(1-\alpha^{-1}[p]^{-1})$ are units exactly as in R37. Old ramified places stay ramified. It follows that $J_m=H_m/(c_{p,E}U_{p,m})$ lies in $\operatorname{Fitt}_{R_m}(X)W[P_m]$.

## Imprimitive interpolation

Let $\chi$ have primitive conductor $f\mid m$ and primitive associate $\chi^*$. Write $X_\ell\in P_m$ for the residue of $\ell$ in every other coordinate, with identity in its own. At $\ell\mid m/f$ put $x=\chi(X_\ell)=\chi^*(\ell)$. For $\varepsilon=\psi_E(\chi^*\circ N)$, the deletion of the primitive Euler factor from Kataoka's partial complex $L$-value at $v\mid\ell$ contributes $1-\varepsilon(v)^{-1}$ and Definition 2.14 includes $(1-\varepsilon(v)/Nv)/(1-\varepsilon(v))$. The product is $1/Nv-\varepsilon(v)^{-1}$, with denominator in the intermediate formula nonzero by complex absolute values. At a split $\ell$ the two $\varepsilon(v)$ have sum $a_\ell x$ and product $\ell x^2$. At an inert $\ell$ one has $Nv=\ell^2$, $a_\ell=0$ and $\varepsilon(v)=-\ell x^2$. Consequently the complete factor at an unramified auxiliary is
$$
 K_\ell(x)=\ell^{-2}(1-a_\ell x^{-1}+\ell x^{-2}).
$$
At $\ell\mid f$ the residue norm is onto also in the inert case, so the character is ramified everywhere over $\ell$ and that factor is absent. Therefore $J_m(\chi)=L(E\otimes\bar\chi^*,1)(\Omega_E^+)^{-1}\prod_{\ell\mid m/f}K_\ell(x)$. The value for $f=1$ is zero.

Let $G_m=\sum_{a\in(\mathbf Z/m)^\times}\zeta_m^a[a]$ and $Y_m=G_m^{-1}\Theta_{E,m}$, with compatible roots. This Gauss element is a $W[P_m]$-unit since its augmentation is $\mu(m)=\pm1$. CRT gives $G_m(\chi)=\mu(m/f)\chi^*(m/f)\tau_f(\chi^*)$ by summing the primitive additive character over the units at the missing primes and rescaling in the $f$-coordinate. The Hecke norm and primitive evaluations proved below give
$$
 Y_m(\chi)=\frac{L(E\otimes\bar\chi^*,1)}{\Omega_E^+}\prod_{\ell\mid m/f}D_\ell(x),\qquad D_\ell(x)=1-a_\ell x^{-1}+x^{-2}.
$$

For a self-contained verification, put $\lambda(z)=2\pi i\int_{i\infty}^{z} f_E(w)\,dw=\sum_{n\ge1}a_n e^{2\pi i n z}/n$ in the upper half-plane, and let $\lambda(a/b)$ denote its cusp limit. Since $f_E$ is a cusp form, this limit exists at every cusp. Projecting to the even symbol and dividing by the same $\Omega_E^+$ as in #52 R31 commutes with all the identities below. The good-prime formula $a_\ell f_E(z)=\ell f_E(\ell z)+\ell^{-1}\sum_{k=0}^{\ell-1} f_E((z+k)/\ell)$ integrates to
$$
 a_\ell\lambda(a/b)=\lambda(\ell a/b)+
 \sum_{k=0}^{\ell-1}\lambda((a+kb)/(b\ell)).
$$
For $(a,b)=1$ and $\ell\nmid b$, removing the unique term whose numerator is zero modulo $\ell$ removes $\lambda(a'/b)$ with $a'\equiv\ell^{-1}a\bmod b$. Multiplying by $[a]$ and summing over units modulo $b$ gives $\operatorname{pr}_b^{b\ell}\Theta_{E,b\ell}=(a_\ell-[\ell]-[\ell]^{-1})\Theta_{E,b}$. This includes $b=1$ with its one trivial residue and $\Theta_{E,1}=0$.

For primitive $\chi$ modulo $f>1$ all the characters under consideration are even. At height $y>0$, orthogonality gives $\sum_{a\bmod f}\chi(a)e^{2\pi i na/f}=\bar\chi(n)\tau_f(\chi)$: invert $n$ for $(n,f)=1$; if $(n,f)>1$, primitivity supplies a unit fixing $na\bmod f$ on which $\chi$ is nontrivial. Hence
$$
 \sum_{a\bmod f}\chi(a)\lambda(a/f+iy)
   =2\pi \tau_f(\chi)\int_y^\infty h(it)\,dt,\qquad
 h(z)=\sum_{n\ge1}a_n\bar\chi(n)e^{2\pi i n z}.
$$
The same finite Gauss identity expresses $h$ as $\tau_f(\chi)^{-1}\sum_a\chi(a)f_E(z+a/f)$. At each of these rational cusps the summand for $z=it$ is $O(t^{-2}e^{-c/t})$ as $t\downarrow0$, using its weight-two cusp expansion. Thus the Mellin integral of $h(it)$ continues the absolutely convergent Dirichlet series $L(E\otimes\bar\chi,s)$ with factor $\Gamma(s)/(2\pi)^s$, and at $s=1$ the limiting right-hand side is $\tau_f(\chi)L(E\otimes\bar\chi,1)$. Taking the even period projection on the left does not change the sum since $\chi(-1)=1$. Division by $\Omega_E^+$ proves the primitive evaluation used above.

## Integral induction

Put $N_\ell=\sum_{g\in P_\ell}g$. Without inverting $D_\ell$ one has
$$
 V_\ell=\frac{K_\ell(X_\ell)-D_\ell(X_\ell)}{e_\ell}
 =-\frac{\ell-1}{e_\ell\ell^2}
 \left[(\ell+1)(1-a_\ell X_\ell^{-1})+\ell X_\ell^{-2}\right]\in R_m
$$
since $e_\ell\mid\ell-1$. Write $\iota_b^m$ for inclusion of the direct factors; set $Y_1=0$. The exact integral identity is
$$
 J_m=\sum_{B\subseteq\{\ell:\ell\mid m\}}\left(\prod_{\ell\in B}N_\ell V_\ell\right)
       \iota_{m/\prod_{\ell\in B}\ell}^m Y_{m/\prod_{\ell\in B}\ell}.
$$
Indeed $N_\ell(\chi)$ is $e_\ell$ if $\ell\nmid f$ and zero otherwise. Evaluation expands $\prod_{\ell\mid m/f}(D_\ell+(K_\ell-D_\ell))$ times the same primitive $L$-value. Integral elements were chosen before characteristic-zero character separation. Because $X$ has trivial action, its displayed Fitting presentation shows that $\iota_b^m\operatorname{Fitt}_{R_b}X$ lies in $\operatorname{Fitt}_{R_m}X$ after inclusion. Induct on the number of primes. Every nonempty $B$ term is in the target Fitting ideal after extending to $W$; subtracting them from $J_m$ proves this for $Y_m$. Multiply by the Gauss unit, then descend faithfully flatly to $\mathbf Z_p$.

## The mixed coefficient and two primes of support

Put $T_q=g_q-1$, $T_r=g_r-1$ for generators, and $h=\gcd(e_q,e_r)$. The coordinate of $T_qT_r$ in $I_m^2/I_m^3$ is the $uv$ coefficient under $g_q\mapsto1+u,g_r\mapsto1+v$ with the other generators sent to $1$ in $(\mathbf Z/h)[u,v]/(u^2,v^2)$. The relations $(1+T_\ell)^{e_\ell}-1$, multiplied by $T_r$ or $T_q$, kill $e_qT_qT_r$ and $e_rT_qT_r$ modulo $I_m^3$. The displayed coefficient map therefore proves its exact order $h$ and gives a splitting. A nonzero coefficient forces $s=2$ by the known rank two and the Fitting inclusion. It lies in $p^{\sum a_i}\mathbf Z/h$, so the usual Kummer sequence, whose dual has free quotient $\mathbf Z_p^2$, gives
$$
 v_p(\#\Sha(E/\mathbf Q)[p^\infty])=\sum_i a_i\le v_p([T_qT_r]\Theta_{E,m})<v_p(h).
$$
For discrete logs $\kappa_q,\kappa_r$, this coefficient is the original modular-symbol sum weighted by $\kappa_q(a)\kappa_r(a)$. For $A=30003$ the two original readings are, up to units, the two conjugation coordinates of the absolute class at $m=qr$
$$
 \sum_{a\in(\mathbf Z/Aqr)^\times}
 (\eta_{137}(a)+\eta_{-219}(a))\,\kappa_q(a)\kappa_r(a)\{\infty,a/(Aqr)\}
 \ \in H_1(X_0(32),\mathbf Z/h).
$$
Indeed use the exact old-conductor formula in [#52 R31, absolute-cycle supplement](../../Astra-ShaPair-94578025-20261204/results/R31-supplement-one-absolute-genus-one-cycle-for-both-hall-moments.md) with $q$ replaced by $m$: at primitive conductor $t_i f$ the same Gauss product holds; at each $\ell\mid m/f$ the old twisted norm factor is $\eta_i(\ell)(a_\ell(E_{d_i})-[\ell]-[\ell]^{-1})$, so $\eta_i(f)$ changes to $\eta_i(m)$. The primes of $A/t_i$ and the period/isogeny factors are the same fixed units outside the exceptions of #52 R39, and only their augmentations act on degree two. The old-character CRT sum cancels the boundary integrally and conjugation gives the opposite signs. For $q,r\equiv3\bmod4$ use the full odd modulus $\gcd((q-1)/2,(r-1)/2)$ and then project to each admissible $p$-component.

Every nonzero degree-two class at any product gives a nonzero coordinate at some one- or two-prime subproduct. Indeed $T_q^2$ and $T_qT_r$ span degree two with the stated orders (for a square the order is $e_q$; $e_q$ is odd so $e_q\mid\binom{e_q}{2}$). Project to the coordinates concerned; the norm relation multiplies the lower quadratic class by $\prod_{\ell\,\mathrm{omitted}}(a_\ell-2)$, since the lower element lies in $I^2$. Nonzero after multiplying implies nonzero before multiplying. At inert auxiliaries $-X-X^{-1}$ is already invertible over $\mathbf Z[1/2]$ for $X$ of odd order $h$, as $(1+X^2)\sum_{j=0}^{h-1}(-X^2)^j=2$. One may normalize these norm relations compatibly over that ring independently of $p$. Unbounded prime support of the quadratic readings remains unproved.


The supersingular ground Fitting inclusion, preserving the same finite elementary divisors, is proved in [R3](R3-supersingular-ground-fitting.md).
